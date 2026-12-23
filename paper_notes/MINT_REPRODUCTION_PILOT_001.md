# MINT-reproduction-pilot-001 — original CPU run result

Date 2026-12-23. User explicitly approved one bounded run with at most 520 optimizer iterations, no Geant4 events, no GPU or paid resources.
Upstream: dr4kan/MINT commit 3ea2682eadec68a3e6e9a844394c735a90ab5dbd.
Workflow commit: 1cced0fc9bf24ff73c1e78d0da158431c45c38d6 on isolated branch research/mint-reproduction-pilot-001.
Run https://github.com/Xuyysy/muon-tomography-research/actions/runs/51287927809, job 158431529647, concluded success. Research record checks run 51287927467 passed but are not physical validation. Public main research revision 43 not changed.
Source SHA and 12 reviewed file blob hashes passed. Original tracked source clean at end. CPU PyTorch 2.8.0+cpu, Python 3.12.3, Ubuntu 24.04.5. pip check passed. Transitive versions logged, not fully pinned beforehand. Missing NumPy warning and checkout Node20 deprecation warning did not prevent completion.
Four upstream tests passed (0.476s), including 20 reported toy optimizer iterations. Original example ran 500 reported iterations, 20,000 synthetic tracks, 1,574,529 parameters, about 128 s (08:35:05–08:37:13 UTC). No retry. Original tests also construct 256 deterministic toy tracks for training and 32 for line-integral shape, so 288 test tracks total; prior proposal only counted the 256 training toy tracks. No Geant4 primary events, no data reads from private storage, no GPU. Standard GitHub-hosted runner. No new transport budget.
Training logs show loss 2307 at iteration 1 and -27.2 at 500 (different minibatches; not held-out performance; not all intermediate losses reported; upstream may skip nonfinite updates). Original source does not write checkpoint nor full 3D grid, only prints eleven sample points.
Ground truth: centred four-cm iron-like cube in 10 cm box, lambda truth 0.57 cm^-1 inside and 3.29e-5 cm^-1 outside. Actual printed x-axis y=z=0:
| x cm | lambda cm^-1 |
|---:|---:|
|-5|0.0000|
|-4|0.0000|
|-3|0.0001|
|-2|0.0000|
|-1|0.0357|
|0|0.0004|
|1|0.0009|
|2|0.0000|
|3|0.0001|
|4|0.0002|
|5|0.0000|
Interior x=-1,0,1 values all far below 0.57; centre 0.0004 (~0.07% truth), maximum of printed interior points 0.0357 (~6.3% truth). Rounded outputs; no claim that printed zero equals exact zero.
Decision: installation and execution success, central cross-section fails to quantitatively recover toy inclusion. Not an independent paper benchmark reproduction. Vertical incident toy rays and per-ray scalar material integral give limited depth identifiability; shifted exit chord, regularization, stochastic quadrature and optimization may also matter. The output alone cannot distinguish these explanations or establish a MINT-specific flaw. Single seed/initialisation not globally controlled by original source; no independent repeat, no comparative baseline, no novel scientific claim. Do not tune or re-run this approved task. Next review: inspect integrated column density and distinguish optimization from depth ambiguity on a separate bounded protocol before requesting another run; consider matched multi-angle/realistic geometry and classical baselines. Keep S0 formal topic and budget unchanged.
