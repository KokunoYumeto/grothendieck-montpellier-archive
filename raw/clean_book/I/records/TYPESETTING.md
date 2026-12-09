# Typesetting measurements

These figures are for the four unedited edition-2 reference masters. The publication build and its end-to-end visual checks follow the page corrections.

| Master | Reference pages | Boxes over 2 pt | Largest overfull (pt) | Missing glyph messages |
|---|---:|---:|---:|---:|
| I_EN_reading | 1219 | 0 | 1.74487 | 0 |
| I_EN_full | 1336 | 0 | 1.88925 | 0 |
| I_FR_lecture | 1212 | 0 | 1.74487 | 0 |
| I_FR_complet | 1328 | 0 | 1.88925 | 0 |

| Reference master | Pages ending above 60% | Share of physical pages |
|---|---:|---:|
| I_EN_full | 14 / 1336 | 1.05% |
| I_EN_reading | 13 / 1219 | 1.07% |
| I_FR_complet | 15 / 1328 | 1.13% |
| I_FR_lecture | 12 / 1212 | 0.99% |

The two English reference builds and FR complet produced local Lua font caches after input discovery. The two-pass logs and compile manifests record the warning. The French reading reference passed input capture. The fill census uses the supplied edition-2 physical page function, includes drawings, and excludes running furniture and the scan margin. A fresh build on the warm cache is required for publication.

## Two-pass proofs of the corrected-source projection

The four masters in this intermediate snapshot include the registered source leaves and the page corrections available at assembly. Manuscript review was continuing. Each form underwent two consecutive LuaLaTeX passes. Both passes produced the same page count, zero boxes over 2 pt, zero missing-glyph messages and zero unresolved references. The fill census covers the physical pages in each second-pass PDF.

| Form | Pages | Largest overfull box (pt) | Pages ending above 60% of page height |
|---|---:|---:|---:|
| French reading | 1,219 | 1.74487 | 16 (1.31%) |
| French complete | 1,397 | 1.88925 | 18 (1.29%) |
| English reading | 1,222 | 1.74487 | 13 (1.06%) |
| English full | 1,404 | 1.88925 | 17 (1.21%) |

The per-form source registers, build measurements with master/PDF/log hashes and individual short-page locations are in `proofs/continuation/corrected_source_trial/`. Later source changes require a fresh assembly and proof.
