# Muon Tomography Research

Research on muon tomography, physical modeling, statistical inference and imaging.

**Current phase: open research-question selection.** No final method, paper claim or new experiment has been approved. The project starts with scientific questions, prior-art review and data feasibility rather than inherited algorithm assumptions.

## Start here

- [Current research state](research_context/STATE.json)
- [Collaboration and continuation rules](AGENTS.md)
- [Lightweight workflow](research_context/WORKFLOW.md) and [skill routing](research_context/SKILL_ROUTING.md)
- Record indexes: [literature](literature/INDEX.json), [data](data/INDEX.json), [experiments](experiments/INDEX.json), [paper claims](paper/CLAIMS.json)
- [Question-selection protocol](research_questions/SELECTION_PROTOCOL.md)
- [Literature inventory](literature/README.md)
- [Data access and provenance](data/README.md)
- [Publication evidence](paper/README.md)

**Checks:** `python3 tools/check_research.py` and `python3 -m unittest discover -s tests -v`. Hosted CI runs only these small consistency checks, not simulations or scientific validation.

Previous work in [muon-imaging-reconstruction](https://github.com/Xuyysy/muon-imaging-reconstruction) remains a historical reference. Its models, baselines and negative results may be reviewed and reused, but are not automatically accepted as evidence for a new question. No code or raw data has been migrated.

This repository is public. Do not commit restricted datasets, credentials, private workspace details or unpublished material not approved for release. No license has been selected yet; external assets retain their original terms.
