# How the run worked: Q156x9_04_156-9_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_04_156-9_021

Page: cote 156-9, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 12:39:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 2 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: P04 (none (G03 x0.85)), P11 (none (G05 x0.91)).

## The log

```
2026-12-03 12:27:42 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=16
2026-12-03 12:29:18 UTC  CROP  P01 P01_c01.jpg scan_box=673,117,1064,206 size=700x159
2026-12-03 12:29:18 UTC  CROP  P02 P02_c01.jpg scan_box=1096,197,1635,364 size=700x217
2026-12-03 12:29:19 UTC  CROP  P02 P02_c02.jpg scan_box=402,358,862,441 size=700x126
2026-12-03 12:29:19 UTC  CROP  P02 P02_c03.jpg scan_box=1191,569,1519,681 size=700x239
2026-12-03 12:29:19 UTC  CROP  P02 P02_c04.jpg scan_box=1347,706,1519,829 size=700x501
2026-12-03 12:29:19 UTC  CROP  P05 P05_c01.jpg scan_box=1129,1129,1368,1235 size=700x310
2026-12-03 12:29:19 UTC  CROP  P06 P06_c01.jpg scan_box=260,1348,920,1476 size=700x136
2026-12-03 12:29:19 UTC  CROP  P06 P06_c02.jpg scan_box=875,1267,1571,1408 size=700x142
2026-12-03 12:29:20 UTC  CROP  P07 P07_c01.jpg scan_box=947,1371,1205,1443 size=700x195
2026-12-03 12:29:20 UTC  CROP  P08 P08_c01.jpg scan_box=906,1576,1107,1661 size=700x296
2026-12-03 12:29:20 UTC  CROP  P09 P09_c01.jpg scan_box=291,1769,719,1846 size=700x126
2026-12-03 12:29:20 UTC  CROP  P10 P10_c01.jpg scan_box=487,1818,804,1934 size=700x256
2026-12-03 12:29:20 UTC  CROP  P10 P10_c02.jpg scan_box=1119,1779,1429,1924 size=700x327
2026-12-03 12:29:20 UTC  CROP  P12 P12_c01.jpg scan_box=1078,1976,1246,2097 size=700x504
2026-12-03 12:29:21 UTC  CROP  P13 P13_c01.jpg scan_box=317,2116,458,2212 size=700x477
2026-12-03 12:29:21 UTC  CROP  P14 P14_c01.jpg scan_box=906,2160,1210,2246 size=700x198
2026-12-03 12:29:21 UTC  CROP  P17 P17_c01.jpg scan_box=19,1348,187,1508 size=700x667 on=page.jpg
2026-12-03 12:29:21 UTC  CROP  P18 P18_c01.jpg scan_box=267,1300,825,1484 size=700x231 on=page.jpg
2026-12-03 12:32:04 UTC  READINGS  places=17 letters=33 seen_sha256=bf395d400dad6bdad59e7e920e9dd5e35e4471182b4e96c2fe6d31c4139690b6
2026-12-03 12:33:40 UTC  CROP  P06 P06_c03.jpg scan_box=763,1305,999,1419 size=700x338
2026-12-03 12:33:40 UTC  CROP  X01 X01_c01.jpg scan_box=280,1255,591,1379 size=700x279 on=G03
2026-12-03 12:36:07 UTC  APPLY  places=17 changed=10 page_sha256=038a44f83aa2f266d99cad8ae29093b29f295ba4dfc8ba9a820cadc810e877ef answers_sha256=03d74a6f81248960745b754dbd5e2512ce6236a08d725613f97e5c995d3e5d54 unknown_commands=0
2026-12-03 12:36:07 UTC  DONE  all conditions hold
2026-12-03 12:39:00 UTC  DONE  all conditions hold
```
