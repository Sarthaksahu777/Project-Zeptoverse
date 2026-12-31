# Repository map

```text
Project-Zeptoverse
├── review-packages           Standalone ZIPs for technical review
├── assets/overview           Masthead, research map and generator
├── studies
│   ├── 01-belle-ii
│   ├── 02-rare-kaon-decays
│   └── 03-molecular-edm
│       ├── manuscript/preprint    PDF, article and bibliography
│       ├── src → data → figures   Analysis and derived products
│       ├── validation             Preserved checks
│       └── supplementary          Assumptions and evidence
├── phase-ii                 Follow-up studies and manifest
├── project-docs             Shared layout, provenance and review
└── tools                    Replay, figures and verification
```

See [current release provenance](licensing-update.md) and [review downloads](../review-packages/README.md). Each study keeps its canonical article under manuscript/preprint. Earlier manuscript/main and manuscript/v2 files remain historical records.

The same study layout applies to all three. External inputs are identified through the literature inventories and [reproduction guide](reproduction.md). The [migration inventory](migration.csv) maps original package paths to their canonical equivalents.
