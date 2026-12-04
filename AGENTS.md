# Project context and maintenance

This workspace contains the project **Shared Problem Solving Through Personal AI Agents**.

## Read before working

1. Read `PROJECT.md` before making project decisions or changes.
2. Treat it as the canonical project context. Read relevant detailed sections before changing their subject matter.
3. Explicit newer user instructions override older specification content. Reconcile the specification with those instructions.

## Keep PROJECT.md current

The user explicitly requested an AI-oriented Markdown specification that remains updated.

- Update `PROJECT.md` during every substantive project task when decisions, requirements, scope, architecture, open questions, implementation state, or relevant findings change.
- Complete the update before the final response for that task. Do not postpone it until the user asks again.
- Distinguish `confirmed`, `proposed`, `open`, `deferred`, and `superseded`. Never promote an assistant recommendation to a user decision without evidence.
- Keep implementation state separate from decision status. Record only features actually built and checks actually performed.
- Update affected sections together; do not append a new statement while leaving contradictory current-state text elsewhere.
- Preserve stable requirement/decision/question IDs. Resolve or supersede entries explicitly instead of silently changing their meaning.
- Increment `spec_revision` and update `last_updated` for substantive changes. Use the user's Asia/Shanghai date context.
- Add a concise change-log entry describing the material change. Keep the specification focused on current state rather than copying the conversation transcript.
- Prefer explicit fields, relationships, status labels, constraints, and verifiable statements over promotional prose.
- Preserve uncertainty. Unknown identities, model versions, configuration values, and external project relationships must not be invented.
- Routine discussion or no-op checks do not require artificial revisions when the specification remains accurate.

## Product constraints to preserve

- Curiosity, enjoyment, and participation beyond existing expertise are central.
- Existing personal AI agents are the primary entry point; initial discovery is user initiated.
- The first shared problem is building this platform with the initiator and partner.
- Contributions carry a pre-submission AI review identifying the reviewed version and AI model/version. Critical AI reviews are allowed.
- Human peer review, AI assessment, lightweight reactions, and generated syntheses must remain distinguishable.
- Interest, usefulness, and evidential support are separate signals; popularity is not proof.
- Preserve authorship, evidence, limitations, disagreements, and relationships to prior work.
- GitHub, Supabase, exact schemas, and hosting choices remain proposals unless the current specification records a subsequent decision.

## Scope of the maintenance instruction

Maintain the specification when working on this project. This instruction does not create a background service, scheduled automation, or automatic synchronization with unrelated chats or external agents. External agents must be given access to these files and instructed to follow them.

When discussing unresolved product choices, continue the requested Grill Me style with explicit recommendations and dependency-aware questions. When the user directly requests an authorized documentation or implementation task, perform it and update the specification without adding an unnecessary confirmation step.
