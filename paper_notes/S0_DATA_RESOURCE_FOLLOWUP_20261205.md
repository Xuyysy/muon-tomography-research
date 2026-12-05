# S0 data resource follow-up — 2026-12-05

Documentary checks only; no new simulation, training, or scientific claim.

## D001 publisher file manifest
Source: https://doi.org/10.57760/sciencedb.j00186.000zw ; publisher file listing observed via screenshot. Download controls present. Listed sizes and MD5 (publisher values, not independently computed):
- T_sand.root — 595.78 MB — d2c76e344533ed5a49ae036a7e4977ba
- copperandtungsten.root — 467.09 MB — 068252a327cb65bbf3005255e27ec637
- zhong.root — 712.70 MB — 703f7914d826a27cc9ce82243d72133f

No D001 file bytes obtained in analysis environment; direct download URL, license, schema and calibration remain unverified. Start with smallest file, verify publisher MD5 and compute SHA256, inspect ROOT metadata and bounded event sample; no raw files in Git.

## D004 Muograph simulation
https://github.com/MaximeLagrange/muograph/tree/626b86d7bee3808a0ce47a0d9f0dfbd0bab6913a
Repository tree and two specs.txt files inspected. Iron barrel CSV 22,632,341 bytes (1 million generated muons); marble statue ZIP 31,419,171 bytes (5 million generated muons, six-plane coincidence). Geant4 10.07, CRY, six ideal thin planes recording true positions; generated counts are not verified stored counts. Repository AGPL-3.0 text inspected; dataset-specific terms and full data bytes not verified. Useful simulation comparator, not real detector validation.

## D005 Muoscope experimental telescope
https://github.com/sowuy/Muoscope/tree/b445a604275ed0428dc8489c4da8aa71e765971b
reader.cpp describes 16-byte records with 64-bit hits and time fields, four groups of 16 strips. Small sample 070518/manual-scan-hv6600.dat fetched as base64 and decoded to 176 bytes, consistent with 11 records if that layout applies; event meaning, endianness, calibration and sample representativeness not verified. Git blob f608d69547a6964a9871c8fec9264f2dce7b5614; no independently computed SHA256. Repository license metadata null; no redistribution or scientific use until terms clarified. Telescope response resource, not established scattering target data.

## Other code
https://github.com/DLR-MI/MuonEM/tree/305609c263eae42086e2e7aa9e78196285fac284 README says repository under setup; no reusable complete algorithm or data verified at that snapshot.
