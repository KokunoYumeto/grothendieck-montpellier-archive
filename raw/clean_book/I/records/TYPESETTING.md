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
