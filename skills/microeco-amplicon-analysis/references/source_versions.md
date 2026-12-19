# Cloned official sources and versions

Clone date: 2026-12-19. All repositories are cloned locally under `references/sources/`.

| Repository | Official URL | Local folder | Commit | License |
|---|---|---|---|---|
| `microeco_tutorial` | https://github.com/ChiLiubio/microeco_tutorial | `sources/tutorial/` | `2df9bbccb70694230d83fbfbb9447a466beee13d` | CC0-1.0 |
| `microeco_protocol_v1` | https://github.com/ChiLiubio/microeco_protocol_v1 | `sources/protocol/` | `a24f82eec6e4812fdfe86281f32da4b506621008` | GPL-3.0 |
| `microeco` | https://github.com/ChiLiubio/microeco | `sources/microeco/` | `cc489905c9092eba2b4821bd705eafe52fdec80f` | GPL-3.0 |
| `file2meco` | https://github.com/ChiLiubio/file2meco | `sources/file2meco/` | `1aeb33d144eba25d12eb1d488f0930b5264d05e5` | GPL-3.0 |

Version information read from the cloned repositories:

- `microeco` DESCRIPTION: version **2.5.1**.
- `file2meco` DESCRIPTION: version **1.0.0**.
- `microeco_tutorial/README.md`: written and tested with `microeco` v2.4.0; generally compatible with current v2.5.0.
- `microeco_protocol_v1/README.md`: minimum R 4.4.0; requires `microeco >= 2.4.0` and `file2meco >= 0.9.0`.

Primary citations:

- Liu C. et al. A workflow for statistical analysis and visualization of microbiome omics data using the R microeco package. *Nature Protocols* (2026; online 2025). https://doi.org/10.1038/s41596-025-01239-4
- Liu C. et al. microeco: an R package for data mining in microbial community ecology. *FEMS Microbiology Ecology* (2021). https://doi.org/10.1093/femsec/fiaa255
- Liu C. et al. microeco 2: A comprehensive R package for downstream analysis of microbiome omics data. *iMeta* (2026). https://doi.org/10.1002/imt2.70132

Run `python scripts/verify_official_sources.py` from the skill folder to confirm that the cloned files and key official files are still present.

The GitHub version of this skill intentionally omits nested `.git` directories and the heavy tutorial `docs/`, `Images/`, and `basic_files/` directories, plus the non-amplicon Protocol input folders. The full local clone under `C:/Users/lenovo/.codex/skills/microeco-amplicon-analysis/references/sources/` is retained for complete local reproduction.
