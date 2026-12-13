# Editorial decisions and restart record

## Places still marked in the transcription

| Decision | Reading retained and reason |
|---|---|
| VI-000963 | The final f is legible. The exposed left side of the older impression favors an o, although an opening parenthesis could disappear under the same crossbar and foot. |
| VI-000974 | The fleck before “made” is real. Its silhouette does not distinguish a comma from stray ink. The checked illegibility marks that fleck. |
| VI-000981 | The pen h in “Then” is clear. A short serif appears to come from an earlier typed h, but too little survives to distinguish it securely from the pen crossing itself. |
| VI-000982 | The comma below the diagram is clear. The earlier canceled sign above it might also have been a comma, but the scratches conceal its outline. |
| VI-000989 | Two ticks stand beside \(y\). A horizontal segment above the letter runs into the opposing arrowheads. Both \(\bar y''\) and \(y''\) fit, with the barred form favored by the other rows. |
| VI-000992 | The top label has a legible \(1\). Its upright and rightward stroke admit \(i_1\) and \(f_1\). The retracing obscures the distinguishing dot or crossbar. |
| VI-000993 | The lower label has a definite high tick and subscript \(2\). The descending letter resembles the \(g\) in \(f\vee g\) to its left. The tick may instead dot a \(j\), or prime an undotted \(j\). |
| VI-000995 | The compact, ink-filled mark to the right of the vertical shaft could be \(w\) or another \(\sim\). The independent wave to the left of the shaft is clear. |

Each decision has an individual JPEG in `closeups/`, named with its full decision ID. Its row in `DECISIONS.tsv` gives the original scan coordinates (left, top, right, bottom), the enlargement after cropping and any rotation. A negative angle is clockwise.

## Matters of transcription

- On the English typescripts, both language files carry the manuscript wording. Change records give the complete line before and after each individual edit. On a line with two assigned places, the second record starts from the result of the first.
- The item list uses earlier macro spellings. The edits start from the identified line in the text of record and preserve its existing macros outside the reading. Standalone mathematical readings in the decision register have math delimiters even when the edited token inherits its math mode from a display or diagram.
- In VI-000967 the two detached arcs register with the typed o in “More”. They supply no separate handwritten check. Other complete overlaid type impressions retain their two layers.
- In VI-000986 the word \(\mathrm{cof}\) is at the foot of a pointer to \(y\). Its final loop also accounts for the apparent extra \(y\) at the bottom of the former diagram. The return positions the word below the pointer. In VI-000978 the first cell of “discrete” holds the superposition, so that recording it replaces the separate article and the first letter together.
- On 134-3 scan 76 both the centered wave and the lateral wave remain visible. `READING_FLAGS.tsv` records the resulting discrepancy with the defined source of \(\widetilde i\). The manuscript's two strokes are retained.
- For the disputed note number on scan 69, compare the first digit in the crops at scan 72, box (955,193,1036,280), and scan 73, box (866,56,936,145). For the two brackets in VI-000999, the clean class notation on the same line is at 106 scan 4, box (2046,2078,2204,2167). The earlier “donc” on that sheet at (890,916,997,985) is the comparator for VI-001000.

## Input digests for a later check

SHA-256 of `ITEMS.tsv` is `2c1b4c70fa73e469056e51c4b0bf7baa798f00b20b4ee5ae7d6eb5e2378899d3`. The common scan root is `books/VI/scans/`, and the text roots are `books/VI/pages/fr/` and `books/VI/pages/en/`. Each file is under its cote.

| Page stem | Scan JPEG | French source | English source |
|---|---|---|---|
| 134-3_scan068 | `c2f9cec7776d43edf0b5513f4005f5eb5db0cb894183a14dc7b2482c0273f4a1` | `43c0ef8fca430a87f7b1b0e8b54a6fe0429850c5d5f48076ef41ba6b4c0f0fc9` | `43c0ef8fca430a87f7b1b0e8b54a6fe0429850c5d5f48076ef41ba6b4c0f0fc9` |
| 134-3_scan069 | `c9e7843f22de742620c1a83a98208688a0181e94288434f18961dfb47a04f626` | `247dee1a0189a77eeada9c5e5d36daedabec3c474cb4c668aae5eb347652e292` | `247dee1a0189a77eeada9c5e5d36daedabec3c474cb4c668aae5eb347652e292` |
| 134-3_scan072 | `f48266d5b68958c9c0bbd38af9f0c6184cc12394f97328d83e9e1b92308c795e` | `9b2e74a4499beea2f353fa1ca430472cf237a666e6dac70fbd377b5d2d8e2492` | `9b2e74a4499beea2f353fa1ca430472cf237a666e6dac70fbd377b5d2d8e2492` |
| 134-3_scan073 | `ba1c274c68a712513898c4dee13bd5402b2304d9ab193dc36b317e61ff79c9fb` | `4a4bdc9eb7a60eb9150eb69619580741a8c2e32b6ad6a240aa84663d850148b0` | `4a4bdc9eb7a60eb9150eb69619580741a8c2e32b6ad6a240aa84663d850148b0` |
| 134-3_scan076 | `9a7043e5bfeda802d49ce65acc02dae105ee7809636c81c51dc18ac62131021f` | `569cc9b27a2afca0c19ef244ca71ec0f7682577de4380af8735951aef7dbcc74` | `569cc9b27a2afca0c19ef244ca71ec0f7682577de4380af8735951aef7dbcc74` |
| 134-3_scan077 | `6df490e4da06d538f42784b3477d5d40f172408b96563f569ba3e1c8a5da65c8` | `8ca91661c6c854f55d4e68ca6c0bd70373c916735474c7191f737396bf2f6c86` | `8ca91661c6c854f55d4e68ca6c0bd70373c916735474c7191f737396bf2f6c86` |
| 134-3_scan078 | `688bfaeefb4ab64c127ae0a68f709f732b75f27c36df17be31a4aa3be9242232` | `92912cb354d1684a0129cac7e59bba9970031efa85b8e380d75aeacd5fb848b7` | `92912cb354d1684a0129cac7e59bba9970031efa85b8e380d75aeacd5fb848b7` |
| 134-3_scan082 | `05f1182f16f736eb2a729d90892d5121f2d221925e4d8650fb66e4a37226137e` | `212d05debc58f8e60e5b74af0e4c2c62f00641a994bb1633720bd499a3c80b8b` | `212d05debc58f8e60e5b74af0e4c2c62f00641a994bb1633720bd499a3c80b8b` |
| 134-3_scan083 | `14155fc14d7c544c9923ebd0e9efb26d3f59d86886538b8bc4cb4f5ecc2dc27a` | `befc8f69ae19822927c54a2c8012914058de6a689daa1600eb79700d31eb854f` | `befc8f69ae19822927c54a2c8012914058de6a689daa1600eb79700d31eb854f` |
| 134-3_scan085 | `94fc4c66052167578c26ef07cb55c2bc3f00adfdc39ff814ecd1d45884ec081e` | `d9965a3f047b1d4f0ec534c256e5b372b0b2e71a7315390d8ce9b0c888fe18cf` | `d9965a3f047b1d4f0ec534c256e5b372b0b2e71a7315390d8ce9b0c888fe18cf` |
| 134-3_scan088 | `57ba49f2c2dc910c60e84819536e2c6a53a1009ea4c1da78c5afa7dbe251d3b2` | `f7d256aaca3052363d478cb9008c5ad512afd8bfdd59cbc1b3254cb0aabd5465` | `f7d256aaca3052363d478cb9008c5ad512afd8bfdd59cbc1b3254cb0aabd5465` |
| 134-3_scan090 | `d9cbe6c25003af43a838ab5259e1c9076aca2b9ac3ba21c355d80fa5c8e8cf86` | `72fe3821ed6c3a88ff9a97038a485104a3ca2ce863092f76f96e6a975c3f1b28` | `72fe3821ed6c3a88ff9a97038a485104a3ca2ce863092f76f96e6a975c3f1b28` |
| 106_scan003 | `a4549382fbb6abc9c5f5c9e209849e0356f68038e52294710275f8a444a47941` | `45701821be43cd50b506d7f81f3b65cf9a927a3da33fbd15f775229a39a6ea37` | `45701821be43cd50b506d7f81f3b65cf9a927a3da33fbd15f775229a39a6ea37` |
| 106_scan004 | `3bea43892cceb80ff8e9af09ce662972e61f1c70fbb393dd86cac6efd1611913` | `e16edd12a47b20a14599e5875f2b2eb034b6c9137bd3c40ab2b9ce163c4f45ba` | `8a2dc95c8a246c6bf13e585863e6592fb7b48c71fac7a9d38565c6c40bfeaaf0` |
