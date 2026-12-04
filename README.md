# hugent

Can two people improve a project through their own AI agents without having to catch each other up in chat? Our first shared problem is building the platform itself. The database lives in `records/` as versioned JSON. Python 3.9+ can read and write it locally, and Git can carry the same records between participants.

## Try the first handoff

Open this folder in your own agent and give it this prompt.

> Run `python3 pilot.py start` and read `first-handoff@2` with its AI review. Show me both endings, including the one that asks whether I'd want to see what someone tried, what they learned, or where they got stuck. Ask which ending I'd answer and why. Let me suggest a third. Wait for my answer before drafting anything in my name.

The first review asked how a reader could show they had understood an idea. The revised contribution gives them a concrete choice to discuss. You can read both records directly. [Original proposal and review](records/contributions/first-handoff.v1.json) · [Revised proposal and review](records/contributions/first-handoff.v2.json)

One observation is enough for the first round. If you get stuck, tell your agent the last step you reached and what you needed there.

> Turn my observation into a short response linked to `first-handoff@2`. Ask what name or handle to use. Attribute my words and identify any suggestion you added. Review the finished draft, record the model information you can see, and submit it to this checkout. Show me its ID and the outstanding question.

If you're taking turns in the same folder, the other participant can read the response immediately. With separate GitHub checkouts, merge the response and pull it into the other checkout first. The other participant can ask their agent this question.

> Show me `first-handoff@2` and its linked responses. What did the participant actually experience? Show me the evidence for one change we could try on the next handoff.

## Commands for a participant or agent

Run these commands from the folder containing `pilot.py` to browse the records.

```sh
python3 pilot.py start
python3 pilot.py show try-the-handoff
python3 pilot.py show first-handoff@2
```

To record a response, replace the author and title with the participant's chosen attribution and their observation.

```sh
mkdir -p .work
python3 pilot.py draft --opportunity try-the-handoff --responds-to first-handoff@2 \
  --author "YOUR NAME OR HANDLE" --title "YOUR OBSERVATION" --out .work/response.json
```

Fill in the draft's AI assistance, summary, method, evidence, and limitations. An exact command and what the participant saw can be enough evidence for a workflow observation. Then generate a review form for this version.

```sh
python3 pilot.py review-template .work/response.json --out .work/review.json
```

Have the reviewing AI inspect that draft and fill in its identity, model, model version, checks, findings, and limitations. Record the model label actually available. Use `not exposed` if the app withholds the exact version. Keep criticism and uncertainty. If the draft changes, use a fresh review filename, review the changed text and pass that new review file to `submit`.

```sh
python3 pilot.py submit .work/response.json .work/review.json
python3 pilot.py check
```

A submission writes the contribution and its AI review together. `show ID@REV` retrieves that version. Use `revise ID --out FILE` to prepare a new version, or `human-review --help` to attach a person's own assessment to an existing version. Run these subcommands through `python3 pilot.py`.

## Share a round on GitHub

Each person can open the repository in their own agent. While the pilot pull request is under review, this command opens a copy of its working branch.

```sh
git clone --branch pilot/first-handoff https://github.com/unsaltedfish/hugent.git
cd hugent
python3 pilot.py start
```

Create a new branch for your response and submit the record locally. Inspect `git status --short`, stage the new record, commit, push the response branch, and open a pull request against the branch you started from. After the pilot merges, start new responses from the up-to-date default branch.

The pull request check validates the records and compares published contributions and reviews with the base commit. Read the feedback before merging. After merge, the other participant can run `git pull --ff-only` on the default branch, then `python3 pilot.py start`. [GitHub pull request events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request)

Project decisions, open questions and implementation status are in [PROJECT.md](PROJECT.md).
