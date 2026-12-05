# Lightweight research workflow

Use the minimum useful record for the actual work. The goal is a publishable, bounded contribution, not a large management system. Aim for publishability with proportionate effort, without capping scientific ambition: retain high-impact candidates if the data, novelty and feasibility justify them. Select the journal after examining actual results; a higher target warrants stronger validation where needed. No predetermined journal tier, complex infrastructure, exhaustive literature survey, or formal theory is required unless the question needs it.

1. **Choose:** identify a specific gap, feasible data, relevant comparator and plausible paper scope. Keep unpublished topic details private. Record why the candidate is worth a small check and what result would make it unpromising.
2. **Read:** use the relevant pinned skill, public primary sources and available scholarly tools. Add important works to literature/INDEX.json and verified BibTeX to literature/references.bib. Record the actual evidence read, not assumed full-text access. Search notes may be short.
3. **Test:** keep experiment configuration, input identity, source commit, environment, seeds where relevant, metrics, resource approval, outcome and limitations. Reuse data/code only after scope and provenance checks. Use GitHub for bounded checks, Dot for approved heavy tasks. Do not confuse worker completion with review. Preserve failed attempts; do not silently reset budgets.
4. **Write:** accumulate only approved shareable evidence in paper/CLAIMS.json; keep unpublished manuscripts and sensitive results private. Link substantive new empirical claims to reviewed experiment IDs and exact result files. A proof or literature-based claim should use a reviewed source note; do not fabricate a run to support it.
5. **Continue:** update STATE.json once for material progress, verify the pinned commit and reconcile the private handoff. Read historical references only when useful. No automatic cross-service sync.

## Minimal records (schema version 1)

- Literature record: id L..., title, url, evidence_level (metadata, abstract, full_text, code_inspected, reproduced), note. Optional DOI, year, version, code URL, citation key. Searches: date, query, source, note. Record reproduction only after review.
- Dataset record: id D..., kind (experimental, simulated, synthetic, other), source, status (lead_only, verified, unavailable), license, limitations, files. Each file is {path, sha256} for a small approved repo file, or {location, sha256} for an external file. A verified record requires checked license and files; store actual access and schema notes in limitations or a linked report. External files cannot be verified by CI. No raw restricted data or secret URLs.
- Experiment record: id R..., status (proposed, authorized, completed, reviewed, failed, blocked), note, data_ids, source_commit, config_path, environment, seeds, outputs, review. Proposed records can omit execution fields. Authorized/running work belongs in the appropriate execution ledger with exact resource approval; do not use this index as authorization. Completed/reviewed records require source SHA, config, environment, seeds (empty if not applicable) and output file identities. Reviewed requires a review note/path and outputs. Status transitions are checked by reviewer, not this basic validator. All attempts have distinct IDs; this does not replace global compute budget.
- Claim record: id C..., statement, status (proposed, supported, rejected), experiment_ids, literature_ids, note. Supported requires at least one reviewed experiment or a reviewed source-note artifact, and limitations in note. Citing a literature record alone does not prove a novel result. Proof/source_note can be {path, sha256}; the reviewer, not CI, establishes truth. Keep private claims outside the public index until release approved.

## Reuse in a different field

Copy only AGENTS.md, this guide, the generic index formats, validation script/tests and selected skill references; reset all indexes, project identity, formal topic, accepted claims and task status. Do not copy existing budgets, data, old scientific results or project-specific references. Domain-specific skills and environment can be swapped as needed.

No dependency manager, external storage, manuscript compiler or orchestration service is required at this stage. Add only when a concrete research task needs it. The validator is a lightweight consistency check, not scientific certification or an execution scheduler.

## Basic checks

Run `python3 tools/check_research.py` and `python3 -m unittest discover -s tests -v`. GitHub-hosted CI runs both without installing third-party Python packages or generating scientific data. It checks local paths/hashes, record IDs, reference consistency and a small set of status conditions; source commit existence, external files, resource approval, prior-art completeness and the substance of claims still need human/assistant review. Tests use temporary synthetic fixtures only.
