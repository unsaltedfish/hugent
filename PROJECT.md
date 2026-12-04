---
document_type: canonical_project_specification
document_id: shared-problem-solving-project
spec_revision: 7
last_updated: 2026-12-04
timezone: Asia/Shanghai
language: en
audience: ai_agents
working_title: Shared Problem Solving Through Personal AI Agents
project_name_finalized: false
project_stage: first_handoff_pilot
implementation_state: published_git_backed_pilot
maintenance_instructions: AGENTS.md
source_of_product_decisions: user_conversation
---

# 00. Read contract

- PURPOSE: Preserve the project's current intent, confirmed decisions, proposed designs, unresolved questions, and implementation state across agent sessions.
- AUTHORITY: This file is the canonical project context in this workspace. A newer explicit user instruction supersedes this file; reconcile the file before completing the associated work.
- INTERPRETATION: A recommendation is not a user decision. A documented requirement is not an implemented feature. An AI review is not proof of correctness.
- UPDATE_POLICY: Update this file after substantive project decisions, corrections, implementation changes, or discoveries. Keep the current specification internally consistent and append a concise change-log entry.
- READING_ORDER: Read sections 01–04 and 14–16 first. Retrieve entity, workflow, architecture, and source details as needed.
- BOUNDARY: This specification tracks product intent and implementation. The pilot's submitted work and attached assessments live in `records/`.

## 00.1 Status vocabulary

| Status | Meaning |
|---|---|
| `confirmed` | Explicit user intent or a proposal the user explicitly accepted. |
| `proposed` | A suggested design, recommendation, or implementation detail awaiting a product decision. |
| `open` | An unresolved choice or unknown fact. |
| `deferred` | Work intentionally assigned to a later stage. |
| `superseded` | A prior direction replaced by newer user instructions. |

Use separate implementation states: `not_started`, `in_progress`, `implemented`, `verified`. Never infer implementation from decision status.

## 00.2 Conversation provenance

- `SRC-01`: Initial user project summary: broad collaboration, personal-agent entry, contribution opportunities, evidence preservation, review distinctions, candidate sources, and provisional architecture.
- `SRC-02`: User clarification: AI review before submission with AI version indicated; peer review as another assessment path; dynamic synthesis/heat-map presentation; fun, leisure, and curiosity; platform development itself as the first problem.
- `SRC-03`: User explicitly accepted allowing critical AI reviews, separating reaction dimensions, and preserving linked evidence and disagreement. User asked how to establish the initial shared structure and whether GitHub would suffice.
- `SRC-04`: Assistant recommendation: GitHub repository, optional GitHub Pages view, structured records, existing GitHub agent access, and a possible later database-backed platform. This recommendation has not been accepted as a final stack decision.
- `SRC-05`: User requested a detailed AI-oriented Markdown specification in the current folder and ongoing maintenance of that specification.
- `SRC-06` records the user's proposal that the product itself could be a shared database accessed through personal agents. The user sees current LLMs as essential to that experience. The product form remains open.
- `SRC-07` records the user's request for a working database today and for refining the process by developing this project in it. The user authorized GitHub if it is the most direct route.
- `SRC-08` records the user's request to access their existing GitHub repository named `hugent`.
- `SRC-09` records the user's approval to publish the working pilot in a pull request against the public `unsaltedfish/hugent` repository.
- `SRC-10`: The participant requested a structured summary of the next task, or more than one when important, as the handoff ending and approved attribution as `Antoine-dSG`. The assistant's suggested six fields remain proposed.

- `SRC-11`: The user explicitly requested publishing the reviewed response and specification to GitHub.

# 01. Project definition

```yaml
mission:
  status: confirmed
  statement: Enable people and their personal AI agents to collaboratively investigate meaningful problems and build on one another's work.
participation:
  status: confirmed
  domains: [science, engineering, academia, other_fields]
  prior_domain_expertise_required: false
  resources: [personal_ai_access, workflows, tools, ideas, judgment]
  motivations: [curiosity, enjoyment, leisure, collaboration, visible_progress]
primary_interface:
  status: confirmed
  entry_point: participants_existing_personal_ai_agents
  initial_discovery_trigger: explicit_user_request
  website_role_if_built: shared_browsing_and_collective_progress
product_form:
  status: open
  candidate: shared_database_accessed_entirely_through_personal_agents
  standalone_app_or_website_in_candidate: optional
  source: SRC-06
initial_participants:
  status: confirmed
  people: [project_initiator, project_initiators_partner]
initial_shared_problem:
  status: confirmed
  statement: Design and build this platform using its own shared problem-solving structure.
```

The platform should make unfamiliar problems approachable and interesting. A participant can connect existing knowledge to a different field, review another contribution, or supply a new insight. The agent helps explain the connection and suggest a manageable entry point.

The concept is broader than any one profession. A historian contributing outside their field was an illustrative example, not a target-persona restriction.

The platform preserves the collective context that individual agent sessions would otherwise lose: contributions, evidence, methods, disagreements, relationships, and what to investigate next.

Under the shared-database proposal, the common product is a collection of records and a way for participants' agents to read and contribute to it. The LLM hypothesis concerns the interaction. Each agent can use its person's interests to explain an unfamiliar question, turn an informal observation into an attributed contribution, and help the next person understand what others have already tried. Both people can work from the same evidence while receiving different explanations.

# 02. Confirmed decisions

| ID | Decision | Source |
|---|---|---|
| DEC-001 | The primary entry point is the person's existing personal AI agent. | SRC-01 |
| DEC-002 | Initial discovery is user initiated; unsolicited background recommendations are not required. | SRC-01 |
| DEC-003 | Participation should extend beyond existing expertise, using curiosity and useful perspectives as entry points. | SRC-01, SRC-02 |
| DEC-004 | Enjoyment, leisure, and curiosity are central motivations. Problem introductions should be engaging and accessible. | SRC-02 |
| DEC-005 | Participants can review earlier answers or contribute new insights; the process develops over time. | SRC-02 |
| DEC-006 | Contributions require an AI review before submission, with the reviewing AI's model/version identified. | SRC-02, SRC-03 |
| DEC-007 | A critical or uncertain AI review does not prevent submission. Mandatory review is a disclosure requirement, not mandatory AI approval. | SRC-03 |
| DEC-008 | Human peer review is another assessment path. Its formal procedure remains open. | SRC-02 |
| DEC-009 | Collective assessment should evolve through summaries of evidence and reactions rather than a single project-level pass/fail result. | SRC-02 |
| DEC-010 | Keep interest, usefulness, and evidential support distinct. Preserve disagreements and distinguish AI assessments from human assessments. | SRC-03 |
| DEC-011 | AI syntheses should link to supporting reviews and evidence. Popularity does not establish correctness. | SRC-03 |
| DEC-012 | The first shared problem is building this platform. The initiator and partner will extend it through the shared structure. | SRC-02, SRC-03 |
| DEC-013 | Establish a usable shared information structure first. Hosting and storage choices are still under discussion. | SRC-03 |
| DEC-014 | Maintain a detailed AI-oriented Markdown project specification in this workspace. | SRC-05 |
| DEC-015 | Build a usable pilot now and use actual work on the platform to refine its contribution process. GitHub is acceptable if it provides the direct route. | SRC-07 |
| DEC-016 | Publish the pilot for review in the existing public GitHub repository. | SRC-08, SRC-09 | 
| DEC-017 | End handoffs with a structured summary of the next task, or several tasks when judged important. Exact fields remain proposed. | SRC-10 |

## 02.1 Success and assessment semantics

- `confirmed`: The user described AI-reviewed and peer-reviewed work as two paths for assessing success. Preserve both paths in the design.
- `confirmed`: The product should make participation enjoyable and support evolving shared understanding.
- `open`: Operational success measures, retention measures, and pilot completion criteria have not been selected.
- `proposed`: Assess whether participants return voluntarily, find unfamiliar problems inviting, and build on earlier work. These are candidate measures, not agreed thresholds.
- `proposed / not accepted as a requirement`: The assistant initially suggested that only externally adopted contributions should count as success. Do not impose this as the project's sole success criterion.
- Reviews can accumulate: the two assessment paths need not be mutually exclusive. The exact relationship between informal human review and formal paper-like peer review is unresolved.
- Preserve the distinction between a submitted contribution, a particular completed check, the community's evolving assessment, and a finding incorporated into current understanding.

# 03. Product requirements

| ID | Status | Requirement |
|---|---|---|
| REQ-001 | confirmed | Agents can discover opportunities and retrieve enough context to explain them to their users. |
| REQ-002 | confirmed | Discovery explains why a problem might interest the person, a manageable first step, and its connection to the larger effort. |
| REQ-003 | confirmed | Large problems connect to concrete opportunities with purpose, existing knowledge, materials, next actions, and assessment expectations. |
| REQ-004 | confirmed | Users can investigate within their usual AI interface using their own tools and resources. |
| REQ-005 | confirmed | Contributions preserve authorship, methods, evidence, limitations, and relationships to earlier work. |
| REQ-006 | confirmed | Pre-submission AI reviews identify the reviewed version and reviewing AI model/version; negative findings remain visible. |
| REQ-007 | confirmed | Human reviews and further contributions can challenge, refine, reproduce, or extend earlier work. |
| REQ-008 | confirmed | The collective view preserves disagreement and separates interest, usefulness, and evidential support. |
| REQ-009 | confirmed | All participating agents, and any website if built, use the same underlying records and rules. |
| REQ-010 | confirmed | Participants can retrieve reviews, updates, discussions, and the relationship of their work to the larger problem. |
| REQ-011 | confirmed | AI agreement alone cannot establish scientific correctness; some claims require experiments, reproduction, or expert judgment. |
| REQ-012 | confirmed | The initial working problem is the platform's own development. |
| REQ-013 | confirmed | Project documentation remains synchronized with actual decisions and implementation. |
| REQ-014 | proposed | Discovery uses compact summaries, with full briefs and evidence retrieved on demand. |
| REQ-015 | proposed | Personalization stays primarily with the participant's agent, minimizing collection of private user history. | 
| REQ-016 | confirmed | A handoff ends with a structured summary of the next task, including several tasks when important. The exact format remains open. |

# 04. Initial scope and changes to earlier plans

## 04.1 Current starting point

- `confirmed`: Build the shared structure, then use it with the partner to develop the platform.
- `confirmed`: The platform-building problem should allow participation through review and new insights.
- `implemented` under DEC-015. The first database is a Git repository of JSON records. Codex used a separate review task and submitted two versions of a proposal about how to end a handoff. A response attributed to Antoine-dSG is recorded on branch `response/structured-next-task`; the partner's response and retrieval remain open.
- `proposed` (SRC-06) — Run an entire collaboration through the founders' personal agents. This could also be the long-term product form.
- `open`: Which AI applications the two participants will use, and which authenticated tools those applications support.
- `proposed`: Limit the initial infrastructure to what supports one complete collaboration cycle.
- `proposed`: Keep platform knowledge records separate from executable application code, even if both live in one repository.

## 04.2 Superseded or unselected starting points

- `superseded as first milestone`: Preparing three complete example problems from different domains before starting the prototype. The user selected the platform-building problem as the immediate starting point.
- `proposed for later`: Add problems from other domains to test whether the collaboration and introduction formats generalize.
- `proposed, not committed`: Approximately 20 launch problems with several contribution routes each.
- `open`: Long-term storage, hosting, and agent integration. The pilot uses Python and Git-tracked files. GitHub is the intended shared remote for this trial. Supabase, PostgreSQL, FastAPI and custom MCP tools remain alternatives.
- `open`: Recognition mechanics, rewards, gamification, commercial model, reviewer funding, and formal peer-review governance.

# 05. Participation and contribution model

## 05.1 Roles

These are logical roles, not finalized account or permission types:

- `participant`: A person exploring or contributing through their own agent.
- `personal_agent`: Helps discover, explain, investigate, prepare submissions, and retrieve updates on behalf of a person.
- `contributor`: A participant associated with a specific contribution; authorship and AI assistance should be recorded distinctly.
- `ai_reviewer`: Produces an assessment tied to a specific contribution version and identified model/version.
- `human_reviewer`: Supplies human assessment; relevant expertise and independence may matter depending on the claim.
- `problem_steward`: Maintains a problem's context and opportunities. This role is proposed; ownership and powers remain open.
- `recipient_or_source_project`: A person or external project that may use results. A recipient is desirable, but external adoption is not an agreed universal admission gate.

## 05.2 Supported conceptual contribution types

The following are in the product vision. The pilot accepts free-text contributions with evidence, limitations and links, including workflow proposals and responses. Specialized forms for each type remain open.

- Check an assumption or reasoning step.
- Reproduce a result or experiment.
- Find relevant evidence, datasets, or methods from another field.
- Compare conflicting findings.
- Construct a counterexample.
- Produce research, analysis, experiments, code, or tools.
- Improve an analysis or collaboration workflow.
- Critique an earlier contribution.
- Document a failed attempt and what it rules out.
- Contribute a partial result or a new question.

A failed approach can contain useful knowledge. A critique is a contribution to collective progress. Neither needs to be presented as a successful solution.

# 06. Proposed information model

Sections 06.1–06.2 describe the `proposed` full model. Section 06.4 describes the smaller implemented pilot schema.

## 06.1 Shared record conventions

- Stable IDs independent of filenames, website URLs, and future database keys.
- Explicit record type and schema version.
- Author/contributor identity, creation time, and revision information.
- Links to source records, prior work, evidence, and artifacts.
- Separate author claims, reviewer assessments, lightweight reactions, and generated summaries.
- Revisions preserve earlier content and its reviews; they do not silently retarget old assessments.
- Example records and synthetic demonstrations must be labeled and excluded from real participation counts.

## 06.2 Entities and fields

| Entity | Proposed fields and purpose |
|---|---|
| `problem` | `id`, `revision`, `title`, `curiosity_hook`, `short_summary`, `why_it_matters`, `background`, `current_understanding`, `open_questions`, `sources`, `source_relationship`, `stewards`, `opportunity_ids`, `participation_rules`, `data_permissions`. |
| `opportunity` | `id`, `revision`, `problem_id`, `title`, `contribution_type`, `why_it_matters`, `known_context`, `suggested_next_step`, `materials`, `prerequisites`, `estimated_effort`, `expected_output`, `assessment_method`, `related_work`. |
| `contribution` | `id`, `revision`, `problem_id`, `opportunity_id`, `author_ids`, `ai_assistance`, `contribution_type`, `summary`, `claims`, `methods`, `evidence_refs`, `artifact_refs`, `limitations`, `related_contributions`, `pre_submission_review_ids`. |
| `review` | `id`, `target_id`, `target_revision_or_digest`, `reviewer_kind`, `reviewer_identity`, `model_provider`, `model_identifier`, `model_version`, `reviewed_at`, `review_method`, `checks_performed`, `findings`, `supporting_evidence`, `limitations`, `relationship_to_author`. AI metadata applies to AI reviews. |
| `reaction` | `id`, `target_id`, `target_revision`, `participant_id`, `dimension`, `response`, `comment`, `created_at`. Lightweight interest/usefulness signals should not masquerade as evidence-based review. |
| `synthesis` | `id`, `scope_id`, `generated_at`, `generator_model`, `input_record_versions`, `current_findings`, `supporting_evidence_refs`, `disagreements`, `limitations`, `promising_next_steps`, `supersedes_id`. |
| `artifact` | `id`, `contribution_id`, `uri_or_path`, `media_type`, `digest`, `description`, `provenance`, `reuse_permissions`. Storage mechanism remains open. |

## 06.3 Relationships

Candidate relation types: `responds_to`, `supports`, `challenges`, `reproduces`, `extends`, `depends_on`, `supersedes`.

Do not flatten these into an unqualified list of answers. The relationship between two contributions is often part of their value.

## 06.4 Implemented pilot records

| Path | What a participant's agent can do |
|---|---|
| `records/problems/<id>.json` | Read the question, curiosity hook and purpose. |
| `records/opportunities/<id>.json` | Look up the parent problem, materials, next step, expected output and assessment. |
| `records/contributions/<id>.v<n>.json` | Read one submitted version, its timestamp and the AI review of its exact contents. Submit each revision as a new file. |
| `records/reviews/<id>.json` | Record a person's own findings, basis and limitations against an existing contribution version. The first human assessment creates this directory. |

The contribution carries the author's attribution, AI assistance, method, evidence descriptions, limitations and typed links to earlier versions. The attached review carries the reviewer, disclosed model and version, checks, findings, limitations and a SHA-256 digest of canonical contribution JSON. The CLI writes the pair together and checks internal record links. Evidence descriptions and author identities require judgment by the reader. Reaction, synthesis and artifact records remain proposals.

`README.md` is the participant entry point. `pilot.py` implements the schema, editable draft and review forms, validation and lookup. `AGENTS.md` governs development. The earlier Markdown/YAML record representation is superseded for this pilot.

# 07. End-to-end workflow

## 07.1 Participant journey

1. `discover`: The person asks their agent to find interesting problems where they could help.
2. `choose`: The agent explains relevant opportunities, unfamiliar context, and manageable next actions. Reviewing previous work and contributing new insights are both valid choices.
3. `work`: The person and agent investigate in their usual interface with their own resources.
4. `review_before_submission`: Prepare an AI assessment of the exact contribution version. Record model/version, checks, findings, evidence, and limitations.
5. `submit`: Submit the contribution and required review together. Critical findings do not prohibit submission.
6. `validate_record`: Check required metadata, links, review/version alignment, and applicable participation rules. Record validation does not establish correctness.
7. `assess_and_build_on`: People and agents review, react, reproduce, challenge, and extend the work.
8. `synthesize`: Produce an attributable, version-aware account of current findings and disagreements.
9. `follow`: The participant asks their agent what changed, which contribution a review addresses, and what remains open. A website could also display those records.

## 07.2 Version and review invariants

- A review addresses the version it actually examined.
- A changed contribution must not display its earlier review as if the review checked the new content.
- Review findings include uncertainty and limitations, not just a recommendation.
- AI model/version metadata must come from available runtime/provider information. Never invent an exact version.
- `implemented pilot convention / final policy open`: Supply the model identity disclosed by the runtime and write `not exposed` when an exact snapshot is unavailable. Both bootstrap reviews disclose this limitation.
- `implemented pilot convention / final policy open`: Each submitted revision carries a fresh review targeting its ID, revision number and digest. The original revision and its findings remain addressable.
- `open`: Whether and how reviews themselves undergo review. Do not introduce an infinite mandatory review-of-review chain by assumption.
- `open`: Whether pre-submission review uses the same model/session as authoring or a separate reviewer. Independent review must not be claimed without evidence.

# 08. Evolving review map and synthesis

STATUS: The multidimensional, evolving presentation is `confirmed`; the visual encoding and calculation rules are `open`.

- Show interest, usefulness, and evidential support separately.
- Distinguish human reviews, AI reviews, and lightweight reactions.
- Make supporting evidence and unresolved disagreements inspectable.
- An enthusiastic majority must not erase a substantiated objection or counterexample.
- AI-generated summaries describe the state of discussion and evidence; they are not independent scientific validation.
- `proposed`: Display review counts, coverage, and missing assessments. Treat missing evidence as unassessed rather than a zero score.
- `proposed`: Preserve synthesis snapshots with their input versions so readers can identify outdated summaries.
- `open`: Whether the first view is a matrix, heat map, relationship graph, or simpler annotated list.
- `open`: Scales, weighting, reviewer credibility, duplicate reactions, conflict handling, and protections against coordinated manipulation.
- `open`: Who can designate a finding as part of the project's current understanding and how contested designations are represented.

# 09. Agent access and interface design

## 09.1 Logical capabilities

These names describe capabilities, not implemented API endpoints:

```yaml
capabilities:
  - search_opportunities
  - read_problem
  - read_opportunity
  - retrieve_evidence
  - read_related_contributions
  - propose_problem
  - submit_contribution_with_review
  - submit_review
  - record_reaction
  - retrieve_current_synthesis
  - retrieve_updates
```

- Discovery should provide small summaries; agents retrieve deeper working briefs and evidence only when useful.
- Relevant personal history can remain with the user's agent. The platform need not copy that history to explain an opportunity.
- A website URL alone does not guarantee that every AI application can submit authenticated changes.
- `verified`: A filesystem-capable Codex session can use `pilot.py` locally. The initiator's GitHub connection read the repository, published the branch and opened the first pull request. The partner's agent and its remote access remain open.
- `proposed`: Start with existing GitHub tools if they fit those applications. Introduce a product-specific MCP interface when generic repository operations create unnecessary friction.

# 10. Architecture options

## 10.1 Option A: GitHub-based prototype

The Git-backed pilot is merged into `main` under DEC-015 and DEC-016. Its records and tests passed on a hosted runner. The first two-person remote exchange and permanent hosting decision remain open.

```yaml
canonical_storage_in_pilot: git_tracked_record_files
record_format: json
verified_agent_access: filesystem_checkout_and_python_3_9_or_later
pilot_shared_remote: unsaltedfish/hugent
pilot_shared_submission_transport: pull_request
validation: local_cli_and_configured_github_actions_workflow
human_view: optional_static_website
candidate_website_host: github_pages
synthesis_generation_initially: founder_initiated_agent_work
custom_database_initially: unnecessary_if_repository_workflow_fits
custom_mcp_server_initially: unnecessary_if_existing_tools_fit
```

- The repository holds canonical records and history.
- Agents propose contributions and reviews as repository updates.
- Repository checks validate structure and required review metadata.
- Incorporating a contribution record means preserving it in the shared record, not certifying its claims.
- Applying executable product code is a separate engineering action from recording a proposal about that code.
- If built, a generated website displays the same records as of its last rebuild.
- GitHub Pages hosts static content. Authenticated submissions use GitHub tools/APIs or a separately implemented backend.
- A synthesis may initially be refreshed by either founder's agent. There is no assumed always-running AI worker.
- Large artifacts may need separate storage; links and manifests can remain in the repository.
- Main tradeoff: low initial infrastructure burden, but participant authentication, repository operations, concurrent edits, and finely scoped permissions may become awkward.

## 10.2 Option B: Shared database with agent access

Status is `proposed`. Personal agents could provide the entire participant interface. The earlier application design adds an optional website to the same store. The choice of storage engine and access method remains open.

```yaml
shared_capabilities: [read_records, submit_versioned_work_with_review, retrieve_updates]
candidate_storage: postgresql_database
candidate_access_methods: [existing_connector, application_api, mcp_adapter]
optional_components: [dedicated_artifact_storage, review_and_synthesis_worker, website]
candidate_services: [supabase]
candidate_api_frameworks: [python_fastapi]
```

- Shared write operations apply the same rules to submissions from either founder's agent and from any future website.
- Database records preserve versions, authorship, relationships, reviews, and change history.
- Workers can perform structural checks and selected review/synthesis tasks. Their scope, credentials, execution isolation, costs, and funding must be designed before implementation.
- Supabase is a candidate for managed PostgreSQL, authentication, file storage, and database API capabilities.
- A generic database API or administrative MCP server does not automatically provide the product's safe participant workflow; application-level authorization and validation still need design.
- Main tradeoff: more direct control over application interactions and permissions, with more implementation and operational work.

## 10.3 Proposed migration triggers

If the pilot starts on GitHub, these observations could justify moving to a database. A shared database is also a candidate for the initial pilot.

- Participants need direct website submissions or cannot use GitHub accounts/tools comfortably.
- Concurrent contributions and frequent reactions make file-based updates cumbersome.
- Per-user or per-record visibility and permissions become essential.
- Search, notifications, job execution, or relationship queries exceed the simple prototype's needs.

Preserve stable IDs, explicit relationships, and review/version references regardless of initial storage choice. Migration should preserve historical assessments, not only the latest text.

# 11. First problem and bootstrap opportunities

```yaml
problem_key: build_this_platform
record_id: build-this-platform
status: confirmed
objective: Create and evolve a shared problem-solving platform through its own contribution and review process.
first_participants: [project_initiator, project_initiators_partner]
```

The original opportunity keys below remain planning references. Two live briefs implement parts of these ideas. `try-the-handoff` asks a reader to pick up earlier work. `improve-one-step` invites an observation and a small process change.

| Key | Opportunity | Candidate output |
|---|---|---|
| BOOT-01 | Design an enjoyable introduction to the platform-building problem. | A short invitation, accessible explanation, and example contribution routes. |
| BOOT-02 | Propose and critique the contribution/review format. | Record templates, sample versions, and an assessment of what they omit. |
| BOOT-03 | Implement the first complete collaboration cycle. | Agent discovery, contribution with AI review, partner response, and updated synthesis. |

Proposed bootstrap sequence:

1. Preserve the current project specification and maintenance instructions.
2. Identify participants' actual AI applications and connection capabilities.
3. Select initial storage and submission transport.
4. Create the smallest record templates, agent instructions, and validation needed for a real contribution.
5. Seed the platform-building problem and a few opportunities.
6. Have the partner complete one contribution or review through their existing agent.
7. Record where the process was confusing, enjoyable, or burdensome; use those observations to improve it.
8. Have the other founder ask their own agent what changed, inspect the reviewed version, and choose a next step. Record any point where they needed help outside their usual agent.

Steps 1, 3, 4 and 5 are complete for the pilot. The GitHub branch carries the database, and pull request validation has passed. Codex exercised the author/reviewer cycle locally. The first review found that simply sending a reply would provide little evidence of understanding. In response, `first-handoff@2` gives the reader two concrete endings to compare. Both revisions and their reviews can be retrieved. A reviewed response on the response branch, `structured-next-task-handoff@1`, records Antoine-dSG's alternative ending. The partner's app, remote access, observations and founder-to-founder handoff remain unverified.

# 12. Future problem repository and sources

STATUS: Future repository preparation is part of the vision. No external opportunities have been imported or validated in this workspace.

| Candidate source | Intended use |
|---|---|
| Vesuvius Challenge | Technical questions related to reading carbonized scrolls. |
| NASA and other public challenges | Defined engineering and public-interest problems. |
| OpenProblems.bio and DrivenData | Research/data tasks with datasets and evaluation methods. |
| OpenAlex and arXiv | Papers, literature context, limitations, and explicitly stated open questions. |
| GitHub issue trackers | Unresolved requests and problems in existing projects. |
| SciStarter | Citizen-science opportunities. |
| GovLab and workshop problem lists | Broader public and academic research questions. |

Preparation procedure from the original project summary:

1. Locate a candidate question.
2. Preserve source, attribution, date, and version.
3. Check for later progress or resolution.
4. Develop concrete contribution opportunities.
5. Identify an assessment method and a potential recipient of results.
6. Record relevant data permissions and participation rules.

Explicitly distinguish `externally_requested`, `platform_initiated_investigation`, and `partner_supported` opportunities. Public availability is not evidence of partnership or permission to copy arbitrary materials.

Source names are research leads, not claims that any listed project currently wants contributions through this platform.

# 13. Risks and hypotheses to test

These are questions for validation, not established failures:

| ID | Hypothesis or risk | Evidence to seek |
|---|---|---|
| HYP-001 | Shared records provide value beyond an agent independently searching the web. | A participant reuses earlier methods, avoids duplicated work, or benefits from a preserved disagreement. |
| HYP-002 | Participation is enjoyable enough to repeat voluntarily. | Participant accounts of curiosity, satisfaction, frustration, and reasons for returning. |
| HYP-003 | People can contribute meaningfully outside their existing expertise. | A contribution that survives relevant scrutiny and a clear account of how the participant entered the problem. |
| HYP-004 | The review burden remains manageable as contributions grow. | Time spent preparing, checking, reviewing, and synthesizing work relative to useful outcomes. |
| HYP-005 | AI summaries represent disagreement faithfully. | Comparison of summaries with underlying reviews, including minority objections and counterexamples. |
| HYP-006 | Existing personal-agent interfaces can support the whole workflow. | A real authenticated discovery/submission/review/update cycle in the participants' selected applications. |
| HYP-007 | Building the platform through itself produces a transferable collaboration model. | Later use on a problem outside platform/software development. |
| HYP-008 | Current LLMs make it practical for two people to interpret and extend the same records through different personal conversations. | One founder submits a reviewed idea. Through their own agent and the shared records alone, the partner can explain the idea in their own terms, identify an unresolved issue, and contribute a response linked to the reviewed version. |

# 14. Open questions and decision dependencies

| ID | Priority | Question | Depends on |
|---|---|---|---|
| OPEN-001 | immediate, partially answered | This Codex session can use the local checkout and read the GitHub repository. Which app will the partner use, and can it submit and retrieve work? | none |
| OPEN-002 | provisionally answered for pilot | The pilot uses Git-tracked JSON and targets a GitHub remote. Does that meet both agents' needs in the actual handoff? | OPEN-001, DEC-015 |
| OPEN-003 | provisionally answered for pilot | Section 06.4 defines the first usable record formats. What changes does the first participant exchange justify? | Observed handoff |
| OPEN-004 | pilot convention implemented | Both first reviews recorded the available model family and disclosed the unavailable exact snapshot. Is this sufficient for the long-term review policy? | OPEN-001 |
| OPEN-005 | immediate | Who may submit, record, revise, and moderate information in the initial workspace? | OPEN-002 |
| OPEN-006 | next | What qualifies as informal human review versus formal paper-like peer review? | Review policy |
| OPEN-007 | next | Who reviews, what expertise or independence is relevant, and how is review work supported or funded? | OPEN-006 |
| OPEN-008 | next | Who generates syntheses, when are they refreshed, and how are mistakes corrected? | Initial workflow and resource choices |
| OPEN-009 | next | How should the review map encode dimensions, counts, disagreements, and missing assessments? | Recorded review/reaction format |
| OPEN-010 | next | What evidence would show the initial experience is enjoyable and worth continuing? | First participant cycle |
| OPEN-011 | later | How should authorship, credit, recognition, and possible rewards work? | Actual contribution patterns |
| OPEN-012 | later | How can discovery encourage exploration across disciplines? | Initial discovery experience |
| OPEN-013 | later | Who uses results, and how much collaboration belongs here versus in source projects? | External problem selection |
| OPEN-014 | later | What licensing, reuse, privacy, and participation policies apply? | Audience, source materials, and hosting choices |
| OPEN-015 | later | How does the platform address spam, duplicate AI output, coordinated reactions, and misleading evidence? | Participation model and observed behavior |
| OPEN-016 | later | What is the funding or business model? | Validated usage and operating costs |
| OPEN-017 | immediate | Should the first pilot test whether both founders can complete the full cycle entirely through their own agents? | DEC-001, DEC-012, SRC-06 |

Continue the Grill Me approach when discussing product choices: make recommendations explicit, ask questions whose prerequisites are settled, and update decisions from the user's answers. Do not ask the user to restate facts already available here or discoverable from the workspace. Directly requested work, such as maintaining this specification, should proceed without an unnecessary interview gate.

# 15. Actual workspace and implementation state

```yaml
workspace: .
participant_entry: README.md
developer_instructions: AGENTS.md
specification: PROJECT.md
record_store: records/
cli: pilot.py
checks: [tests/test_pilot.py, .github/workflows/validate.yml]
implementation:
  local_cli: verified
  local_problem_and_opportunity_records: verified
  contribution_and_review_forms: verified
  checkout_access_from_codex: verified
  github_repository_read_access: verified
  versioned_submission_and_lookup: verified
  local_record_and_history_validation: verified
  agent_performed_pre_submission_review: verified
  automated_ai_review_service: not_started
  informal_human_review_capture: verified
  actual_founder_or_partner_response: published_on_response_branch
  github_pull_request_publication: verified
  github_actions_configuration: verified
  github_hosted_run: verified
  reaction_capture: not_started
  synthesis_generation: not_started
  website_and_review_map: not_started
configuration:
  pilot_database: git_tracked_json_files
  publication_branch: pilot/first-handoff
  intended_remote_host: GitHub
  requested_repository_name: hugent
  github_repository_url: https://github.com/unsaltedfish/hugent
  github_repository_visibility: public
  pilot_pull_request: https://github.com/unsaltedfish/hugent/pull/1
  response_publication_branch: response/structured-next-task
  response_merge_state: pending
  local_git_remote: not_configured_in_this_folder
  deployed_website_url: null
  permanent_storage_and_hosting: open
  partner_agent_application: open
```

The response branch and local database contain one problem, two opportunities, one AI-authored contribution in two reviewed versions, and `structured-next-task-handoff@1`, a participant response attributed to Antoine-dSG with a disclosed same-assistant AI review. Both bootstrap reviews were performed by a separately tasked Codex reviewer who also prepared the opportunity briefs. Separate human-review records and partner responses currently total zero. The participant response is a contribution, not a human-review record. Test fixtures live outside the participant records.

Four local regression tests covered discovery, exact-version lookup, linked responses, separate human reviews, revised work, stale review rejection and comparison against Git history. In a separate trial with two disposable checkouts and a local Git remote, the writer submitted revision 2, committed and pushed it. The reader pulled it, retrieved the previous version and recovered its successor link and the exact new review. The GitHub workflow is configured for pull requests and pushes to main. The partner has yet to try the workflow.

The pilot was published in pull request #1, based on the repository's original `main` commit `7b47feb`. Its first commit matched the locally validated file tree. The hosted workflow passed record and history validation and all four regression tests. [Initial validation run](https://github.com/unsaltedfish/hugent/actions/runs/47288172272)

Response state: the participant requested a structured next-task summary. Task, Purpose, Context, Expected result, First step and Dependencies, plus prioritization and parallel-work guidance, are assistant proposals awaiting acceptance. The participant's reason is unknown. The response passed `python3 pilot.py check`; no partner retrieval or usability trial was performed. The user authorized GitHub publication; this response and specification are published on branch `response/structured-next-task` for pull-request review. The response is not yet merged into `main`. Hosted checks for this response are not recorded as verified. The pilot PR #1 itself is now merged, verified by a GitHub read in this chat.

# 16. Next actions

1. Review and merge the response pull request after its checks pass.
2. Have the other participant retrieve the response against `first-handoff@2`.
3. Try a structured next-task summary in a real exchange and identify the minimum information needed to act. The six-field format remains proposed.
4. Preserve observations, limitations, and new decisions in the shared records and specification.

# 17. Technical references

These references supported the architectural discussion and were consulted on 2026-11-26. Recheck them when implementing version-sensitive behavior.

- GitHub Pages: https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages
- GitHub MCP server: https://github.com/github/github-mcp-server
- GitHub Actions: https://docs.github.com/en/actions/get-started/understand-github-actions
- Supabase database: https://supabase.com/docs/guides/database/overview
- Supabase Data API: https://supabase.com/docs/guides/api
- Grill Me workflow used in discussion: https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md

# 18. Change log

| Revision | Date | Change |
|---|---|---|
| 1 | 2026-11-26 | Created the canonical specification from the complete conversation. Preserved confirmed decisions, separated architecture/schema proposals from user choices, recorded the platform-building first problem, and added workspace maintenance instructions. |
| 2 | 2026-11-27 | Recorded the proposed shared database as a possible complete product, made the website conditional, and defined a two-agent handoff to test the LLM hypothesis. |
| 3 | 2026-12-04 | Built and tested the Git-backed record database. Seeded the platform-building problem, two opportunities and an AI-authored handoff revised after critique. Added participant instructions and a GitHub validation workflow. Publication and the first human round remain pending. |
| 4 | 2026-12-04 | Linked the local checkout to the existing public `unsaltedfish/hugent` repository and verified read access to its initial commit. |
| 5 | 2026-12-04 | Published the pilot in pull request #1, preserved the original repository history and verified the record checks and regression tests on GitHub Actions. |
| 6 | 2026-12-04 | Recorded Antoine-dSG's structured next-task handoff preference and local reviewed response; kept the exact format proposed, updated next actions and local counts, and noted the pilot PR merge. Response publication and partner trial remain pending. |

| 7 | 2026-12-04 | Published the reviewed response and specification on `response/structured-next-task` at the user's request. Response merge, hosted-check verification and partner trial remain pending. Clarified that the local folder is a file snapshot without a Git remote. |
