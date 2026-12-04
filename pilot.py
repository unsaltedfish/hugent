"""A Git-backed record store for the two-person platform pilot. Python 3.9+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone


ROOT = Path(__file__).resolve().parent
RECORDS = ROOT / "records"
RELATIONS = {"responds_to", "challenges", "extends", "supports", "reproduces",
             "depends_on", "supersedes"}
ID_PATTERN = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,99}")
PLACEHOLDERS = {"todo", "tbd", "pending", "...", "placeholder", "fill in",
                "your name or handle", "your observation"}


class Invalid(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def invalid_constant(value):
    raise Invalid(f"Invalid JSON number: {value}")


def read(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys,
                          parse_constant=invalid_constant)
    except (ValueError, OSError) as exc:
        raise Invalid(f"{path}: {exc}") from exc


def pretty(value):
    return json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False)


def digest(value):
    canonical = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"),
                           allow_nan=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def new_id(prefix):
    return f"{prefix}-{uuid.uuid4().hex[:12]}"


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def strings(record, *keys):
    for key in keys:
        value = record.get(key)
        require(isinstance(value, str) and value.strip() and value.strip().lower() not in PLACEHOLDERS,
                f"Fill in '{key}' with text.")


def text_list(record, key):
    items = record.get(key)
    require(isinstance(items, list), f"'{key}' must be a list.")
    for item in items:
        strings({key: item}, key)


def timestamp(record, key):
    strings(record, key)
    try:
        value = datetime.fromisoformat(record[key].replace("Z", "+00:00"))
    except ValueError as exc:
        raise Invalid(f"'{key}' must be an ISO 8601 timestamp.") from exc
    require(value.utcoffset() is not None, f"'{key}' must include the UTC offset.")


def identifier(record, key="id"):
    value = record.get(key)
    require(isinstance(value, str) and ID_PATTERN.fullmatch(value),
            f"Invalid {key}: use letters, digits, underscores or hyphens.")
    return value


def revision(record, key="revision"):
    value = record.get(key)
    require(type(value) is int and value >= 1, f"'{key}' must be a positive integer.")
    return value


def record_kind(record, kind):
    require(isinstance(record, dict) and record.get("kind") == kind, f"Expected kind '{kind}'.")


def target(reference):
    name, sep, number = reference.partition("@")
    require(sep and re.fullmatch(r"[1-9][0-9]*", number), "Use the contribution reference ID@REV.")
    return identifier({"id": name}), int(number)


def check_draft(item):
    record_kind(item, "contribution")
    identifier(item)
    revision(item)
    identifier(item, "opportunity_id")
    strings(item, "author", "ai_assistance", "title", "summary", "method", "limitations")
    text_list(item, "evidence")
    links = item.get("related")
    require(isinstance(links, list), "'related' must be a list.")
    for link in links:
        require(isinstance(link, dict) and isinstance(link.get("relation"), str)
                and link["relation"] in RELATIONS, "Choose a supported relation.")
        identifier(link)
        revision(link)


def check_review(review, item, kind):
    record_kind(review, kind)
    require(identifier(review, "target_id") == item["id"]
            and revision(review, "target_revision") == item["revision"],
            "This review targets a different contribution or revision.")
    require(review.get("target_sha256") == digest(item),
            "The reviewed content changed. Review the current draft and create a fresh review.")
    strings(review, "reviewer", "findings", "limitations")
    if kind == "ai_review":
        strings(review, "model", "model_version", "checks")
        require(review["model"].strip().lower() not in {"unknown", "not exposed", "unavailable", "n/a"},
                "Record the model label available to the reviewer in 'model'.")
    else:
        identifier(review)
        strings(review, "basis")
        timestamp(review, "recorded_at")


def require_new(path, value):
    """Publish the complete UTF-8 file with a no-clobber link on the same filesystem."""
    path.parent.mkdir(parents=True, exist_ok=True)
    stream = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=".writing-", delete=False)
    temp = Path(stream.name)
    try:
        with stream:
            stream.write(pretty(value) + "\n")
        os.link(temp, path)
    except FileExistsError as exc:
        raise Invalid(f"Already exists: {path}. Use the existing record or a new revision.") from exc
    finally:
        temp.unlink()


def save_work(path, value):
    require(not path.resolve().is_relative_to(RECORDS.resolve()), "Keep working drafts outside records/.")
    require_new(path, value)
    print(path)


class Catalog:
    def __init__(self):
        self.problems = {}
        self.opportunities = {}
        self.submissions = {}
        self.reviews = {}
        self.types = {}

    def register(self, name, kind):
        previous = self.types.setdefault(name, kind)
        require(previous == kind, f"ID {name} already belongs to a {previous}.")

    def add(self, folder, value):
        if folder == "contributions":
            require(isinstance(value, dict), "Expected a submission object.")
            timestamp(value, "submitted_at")
            item = value.get("contribution")
            check_draft(item)
            check_review(value.get("ai_review"), item, "ai_review")
            name, rev = item["id"], item["revision"]
            self.register(name, "contribution")
            require((name, rev) not in self.submissions, f"Duplicate submission {name}@{rev}.")
            self.submissions[name, rev] = value
            return f"{name}.v{rev}.json"
        expected = {"problems": "problem", "opportunities": "opportunity", "reviews": "human_review"}[folder]
        record_kind(value, expected)
        name = identifier(value)
        self.register(name, expected)
        if folder == "problems":
            strings(value, "title", "summary", "curiosity_hook")
            self.problems[name] = value
        elif folder == "opportunities":
            identifier(value, "problem_id")
            strings(value, "title", "why_it_matters", "next_step", "expected_output", "assessment")
            text_list(value, "materials")
            self.opportunities[name] = value
        else:
            identifier(value, "target_id")
            revision(value, "target_revision")
            self.reviews[name] = value
        return f"{name}.json"

    @classmethod
    def load(cls):
        db = cls()
        require((RECORDS / "problems").is_dir(), "Cannot find records/problems/ in this checkout.")
        folders = {"problems", "opportunities", "contributions", "reviews"}
        for path in sorted(RECORDS.rglob("*")):
            if path.name.startswith(".writing-"):
                continue
            require(not path.is_symlink(), f"Record paths must be regular files or directories: {path}")
            if path.is_dir():
                require(path.parent == RECORDS and path.name in folders, f"Unknown record directory: {path}")
                continue
            if path.name in {".gitkeep", ".DS_Store"}:
                continue
            require(path.parent.parent == RECORDS and path.parent.name in folders,
                    f"Unexpected file in records/: {path}")
            try:
                expected = db.add(path.parent.name, read(path))
                require(path.name == expected, f"Expected filename {expected}.")
            except Invalid as exc:
                raise Invalid(f"{path.relative_to(ROOT)}: {exc}") from exc
        db.validate_links()
        return db

    def get_submission(self, key):
        require(key in self.submissions, f"Unknown contribution revision: {key[0]}@{key[1]}")
        return self.submissions[key]

    def validate_links(self):
        for item in self.opportunities.values():
            require(item["problem_id"] in self.problems, f"{item['id']}: unknown problem {item['problem_id']}.")
        for key, envelope in self.submissions.items():
            item = envelope["contribution"]
            require(item["opportunity_id"] in self.opportunities, f"{item['id']}: unknown opportunity.")
            if key[1] > 1:
                previous = self.get_submission((key[0], key[1] - 1))["contribution"]
                require(all(item[k] == previous[k] for k in ("author", "opportunity_id")),
                        "A revision must preserve the original author and opportunity.")
            for link in item["related"]:
                other = (link["id"], link["revision"])
                require(other != key, "A contribution cannot link to itself at the same revision.")
                self.get_submission(other)
        for review in self.reviews.values():
            item = self.get_submission((review["target_id"], review["target_revision"]))["contribution"]
            check_review(review, item, "human_review")

    def overview(self):
        for name, problem in self.problems.items():
            print(f"{problem['title']}  [{name}]\n{problem['curiosity_hook']}\n{problem['summary']}")
            for opp in self.opportunities.values():
                if opp["problem_id"] == name:
                    print(f"\n  {opp['title']}  [{opp['id']}]\n  {opp['next_step']}")
        print("\nReviewed contributions")
        if not self.submissions:
            print("  No submissions yet.")
        for name in sorted({key[0] for key in self.submissions}):
            item = self.latest(name)
            print(f"  {item['id']}@{item['revision']}  {item['title']} ({item['author']})")
        print("\nAsk your agent to show one opportunity or contribution with python3 pilot.py show ID.")

    def latest(self, name):
        revisions = [rev for item_id, rev in self.submissions if item_id == name]
        require(revisions, f"Unknown contribution: {name}")
        return self.submissions[name, max(revisions)]["contribution"]

    def show(self, reference):
        if reference in self.problems:
            return {"problem": self.problems[reference],
                    "opportunities": [item["id"] for item in self.opportunities.values()
                                      if item["problem_id"] == reference]}
        if reference in self.opportunities:
            return {"opportunity": self.opportunities[reference],
                    "contributions": [f"{name}@{rev}" for (name, rev), env in self.submissions.items()
                                      if env["contribution"]["opportunity_id"] == reference]}
        if reference in self.reviews:
            return self.reviews[reference]
        if "@" in reference:
            key = target(reference)
            self.get_submission(key)
            keys = [key]
        else:
            keys = sorted(key for key in self.submissions if key[0] == reference)
            require(keys, f"Unknown record: {reference}")
        replies = []
        for (name, rev), env in self.submissions.items():
            for link in env["contribution"]["related"]:
                if (link["id"], link["revision"]) in keys:
                    replies.append({"id": name, "revision": rev, "relation": link["relation"],
                                    "target_id": link["id"], "target_revision": link["revision"]})
        return {"versions": [self.submissions[key] for key in keys],
                "human_reviews": [item for item in self.reviews.values()
                                  if (item["target_id"], item["target_revision"]) in keys],
                "linked_responses": replies}

    def publish(self, folder, value):
        filename = self.add(folder, value)
        self.validate_links()
        path = RECORDS / folder / filename
        require_new(path, value)
        print(path.relative_to(ROOT))


def check_base(ref):
    result = subprocess.run(["git", "diff", "--no-ext-diff", "--no-renames", "--name-only",
                             "--diff-filter=MDT", ref, "--", "records/contributions/", "records/reviews/"],
                            cwd=ROOT, capture_output=True, text=True)
    require(result.returncode == 0, f"Cannot compare published records: {result.stderr.strip()}")
    require(not result.stdout, f"Previously published records must be preserved:\n{result.stdout.rstrip()}")


def review_target(item):
    return {"target_id": item["id"], "target_revision": item["revision"], "target_sha256": digest(item)}


def run(args):
    db = Catalog.load()
    if args.command in {None, "start"}:
        db.overview()
    elif args.command == "show":
        print(pretty(db.show(args.id)))
    elif args.command == "check":
        if args.base:
            check_base(args.base)
        print(f"Validated {len(db.problems)} problem(s), {len(db.opportunities)} opportunity record(s), "
              f"{len(db.submissions)} reviewed contribution version(s), {len(db.reviews)} human review(s).")
    elif args.command == "draft":
        require(args.opportunity in db.opportunities, f"Unknown opportunity: {args.opportunity}")
        links = []
        if args.responds_to:
            name, rev = target(args.responds_to)
            db.get_submission((name, rev))
            links.append({"relation": "responds_to", "id": name, "revision": rev})
        item = {"kind": "contribution", "id": new_id("work"), "revision": 1,
                "opportunity_id": args.opportunity, "author": args.author, "ai_assistance": "",
                "title": args.title, "summary": "", "method": "", "evidence": [],
                "limitations": "", "related": links}
        save_work(args.out, item)
    elif args.command == "revise":
        old = db.latest(args.id)
        save_work(args.out, {**old, "revision": old["revision"] + 1})
    elif args.command == "review-template":
        item = read(args.draft)
        check_draft(item)
        save_work(args.out, {"kind": "ai_review", **review_target(item), "reviewer": "",
                             "model": "", "model_version": "", "checks": "", "findings": "",
                             "limitations": ""})
    elif args.command == "submit":
        db.publish("contributions", {"contribution": read(args.draft), "ai_review": read(args.review),
                                     "submitted_at": now()})
    elif args.command == "human-review":
        item = db.get_submission(target(args.target))["contribution"]
        db.publish("reviews", {"kind": "human_review", "id": new_id("review"), **review_target(item),
                               "reviewer": args.reviewer, "findings": args.findings, "basis": args.basis,
                               "limitations": args.limitations, "recorded_at": now()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    menu = parser.add_subparsers(dest="command")
    menu.add_parser("start", help="Find opportunities and the latest work")
    menu.add_parser("show", help="Read a record and its links").add_argument("id")
    menu.add_parser("check", help="Validate the entire store").add_argument("--base", metavar="GIT_REF")
    draft = menu.add_parser("draft", help="Create an editable contribution")
    for flag in ("--opportunity", "--author", "--title"):
        draft.add_argument(flag, required=True)
    draft.add_argument("--responds-to", metavar="ID@REV")
    revise = menu.add_parser("revise", help="Draft a new version of a contribution")
    revise.add_argument("id")
    review = menu.add_parser("review-template", help="Bind an AI review form to the exact draft")
    review.add_argument("draft", type=Path)
    for form in (draft, revise, review):
        form.add_argument("--out", type=Path, required=True)
    submit = menu.add_parser("submit", help="Record the reviewed contribution as one file")
    submit.add_argument("draft", type=Path)
    submit.add_argument("review", type=Path)
    human = menu.add_parser("human-review", help="Record a person's own assessment")
    human.add_argument("target", metavar="ID@REV")
    for flag in ("--reviewer", "--basis", "--findings", "--limitations"):
        human.add_argument(flag, required=True)
    try:
        run(parser.parse_args())
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
