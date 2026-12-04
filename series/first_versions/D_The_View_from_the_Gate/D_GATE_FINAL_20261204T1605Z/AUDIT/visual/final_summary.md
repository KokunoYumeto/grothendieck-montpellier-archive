# Final visual audit reconciliation

**Result:** complete manual PASS coverage of all **344 final PDF pages**.

Generated (UTC): 2026-12-04T16:04:17.611993+00:00.

The final set contains **85 preserved actual inspections** and **259 new manual inspections**. Every preserved page has an exact prior `PASS`, complete authored review metadata, and old and final PNG files verified to be byte-identical. Every other page has a new complete manual `PASS` bound to the final PDF and raster hashes.

| Edition | Final pages | Preserved inspections | New inspections |
|---|---:|---:|---:|
| main | 167 | 23 | 144 |
| companion | 177 | 62 | 115 |

## Verified identities

- main: `00ec5e6ba4bffaf45f36efc99324fa5e560d163dfe82119943925cd0f02cb617`.
- companion: `c084e1d71d311a5149e7fbd5bac115564e233ec51f82ee87da0170a37031cbaa`.

Current PDF hashes, actual page counts and PDF page labels were checked. All 344 final raster hashes, all original raster hashes, and the recorded contact-sheet hashes were checked against existing files. The final review TSV retains final identities alongside the PDF, raster and contact-sheet identities that were actually inspected.

## Review provenance

Each final row preserves the selected observation, outcome, reviewer and timestamp literally, with its source TSV filename and row number. `inspection_basis` records either `PRESERVE_ACTUAL_INSPECTION` or `REINSPECT`. No prior non-PASS record is promoted to PASS. Original review records remain unchanged, including earlier defects that were subsequently repaired.

The program checks completeness and provenance. It does not inspect images, infer a visual verdict or invent observations. Historical PDF hashes are carried from the original render and inspection records; their still-existing PNG evidence is rehashed, while the two current PDF files are independently rehashed.

Final review TSV SHA-256: `4bd65a23a708a1a524404b384c0fd0469b8b9676989a98c658a30ec359e78c29`.

The JSON companion records every input-file checksum, edition counts and current PDF checksum. All input evidence was checked again for changes before publication of these derived outputs.
