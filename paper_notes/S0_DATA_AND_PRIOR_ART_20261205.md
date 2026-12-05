# S0 targeted public-source follow-up — 2026-12-05

Scope: documentary access and prior-art review only. No new scientific claim, dataset import, event generation, training, or formal topic selection.

## D001: documentary linkage, not file verification
- Science Data Bank: https://www.scidb.cn/en/detail?dataSetId=5c64d8b0b607446eb97ad4bc2ff0cdee ; DOI https://doi.org/10.57760/sciencedb.j00186.000zw. Search index lists zhong.root, copperandtungsten.root and T_sand.root. Direct DOI fetch failed; landing page returned no readable lines. No usable direct download URL or bytes obtained. License and actual access not independently verified.
- MuTEA preprint https://chinarxiv.org/items/chinaxiv-202509.00054 (submitted 2025-08-29), selected web-rendered text, sections III.B–C: six Micromegas layers, 600 x 600 mm sensitive area, X/Y readout and global coincidence between upstream and downstream modules. Paper reports 40 h for tungsten character, 40 h for copper canister plus tungsten, and 64 h for T-shaped sand. File-to-configuration mapping inferred from names, not verified from binary files. Do not treat the three configurations as replicate acquisitions of the same condition.
- Global coincidence may condition the observed population; availability of rejected triggers or upstream-only events is unknown. No blank run, timestamps, independent acquisition IDs, per-plane coordinates/units, calibration covariance, momentum observable or actual event identity verified. The paper is not a substitute for file schema.
- Next file audit: verify license/access; inspect ROOT object keys, classes, entries and branch interpretations, event grouping, plane IDs and units, missing/duplicate hits, run/time identifiers, geometry, blank and selection metadata. Keep raw files outside Git; hash if full file obtained. Event subsamples do not establish independent run-level validation.
- D002 and D003 remain restricted metadata leads; no new access established.

## Prior art: strengthened evidence, no originality claim
- L003 (https://doi.org/10.1103/tl8q-lw81): abstract and indexed passages confirm multiple orientations, inverse Radon and combined depth-of-field experimental imaging. Full text not audited this session.
- L004 MuTEA: selected sections II–III of web-rendered preprint show Bayesian trajectory estimation using scattering angle and lateral displacement, and experimental PoCA improvement. Not reproduced.
- L005 (https://arxiv.org/abs/2606.20180): mixed-version web rendering contains June RHMT summary and July 10 NAMT text; sections 1–3 describe hit residuals, shared momentum scale marginalization, open-field conditional response, 3/4-plane variants and controlled Geant4 evaluation. Version-specific full-text audit remains necessary; do not treat these as new contributions.
- L006 (https://doi.org/10.1016/j.nima.2026.171923): indexed publisher passages describe continuous neural field, Gaussian angle/displacement likelihood, small-object detection limits, simulated benchmarks and real INFN Padova data (reported 1.26 million tracks). Publisher full page inaccessible in this session; code and real-data availability not verified.
- L007 (https://www.sciencedirect.com/science/article/pii/S0168900226005231): indexed publisher text describes hybrid simulated/experimental-noise training and 11 random-seed event groups from collected experimental data. Group independence at acquisition level not established; not a full-text audit.
- L002 TomOpt: https://tomopt.readthedocs.io/en/stable/ and https://doi.org/10.1088/2632-2153/ad52e7 confirm task-aware detector optimization.
- Additional tool lead https://github.com/MaximeLagrange/muograph describes simulated sample data, not independently verified real tracks. https://rodare.hzdr.de/record/3971 describes simulation data; not experimental evidence.

## Method and limits
Consulted pinned experimental-design and scientific-critical-thinking SKILL.md at K-Dense-AI/scientific-agent-skills 4c84072e38c381581b8217a314211d24cc20a4d3, and particle-physics-guide at wentorai/research-plugins bf44b3cd617fa94c8a1b254c5d1987142ca3d631. Applied independent-unit and data-provenance principles, not collider-specific assumptions. No upstream scripts, installs or paid APIs. Procedural reference https://arxiv.org/abs/2609.00065 (already indexed L012).
This is a targeted documentary review, not a systematic review or independent empirical validation. Actual data access and nearest-work version-specific review remain blocking tasks.
