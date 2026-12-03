# How the run worked: Q157x1_52_157-1_261

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_52_157-1_261

Page: cote 157-1, scan 261. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:22 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=18
2026-12-03 15:43:28 UTC  CROP  P01 P01_c01.jpg scan_box=472,359,565,437 size=700x587
2026-12-03 15:43:29 UTC  CROP  P04 P04_c01.jpg scan_box=703,568,1144,651 size=700x132
2026-12-03 15:43:29 UTC  CROP  P04 P04_c02.jpg scan_box=1134,570,1658,636 size=700x88
2026-12-03 15:43:29 UTC  CROP  P05 P05_c01.jpg scan_box=396,709,527,811 size=700x545
2026-12-03 15:43:30 UTC  CROP  P06 P06_c01.jpg scan_box=575,712,905,828 size=700x246
2026-12-03 15:43:30 UTC  CROP  P09 P09_c01.jpg scan_box=609,1175,691,1247 size=700x615
2026-12-03 15:43:30 UTC  CROP  P11 P11_c01.jpg scan_box=1033,1283,1106,1332 size=700x470
2026-12-03 15:43:30 UTC  CROP  P12 P12_c01.jpg scan_box=1240,1281,1391,1345 size=700x297
2026-12-03 15:43:30 UTC  CROP  P13 P13_c01.jpg scan_box=463,1459,620,1534 size=700x334
2026-12-03 15:43:31 UTC  CROP  P15 P15_c01.jpg scan_box=589,1913,681,1975 size=700x472
2026-12-03 15:43:31 UTC  CROP  P18 P18_c01.jpg scan_box=583,2219,1163,2290 size=700x86
2026-12-03 15:43:43 UTC  CROP  P01 P01_c02.jpg scan_box=1054,339,1158,420 size=700x545
2026-12-03 15:44:33 UTC  CROP  P06 P06_c02.jpg scan_box=809,749,894,815 size=700x544
2026-12-03 15:45:11 UTC  READINGS  places=10 letters=10 seen_sha256=2a09131f2b9689752e80aa6699d8954c86a29ffdf2d240ade5f8259ce39344eb
2026-12-03 15:47:57 UTC  APPLY  places=10 changed=9 page_sha256=3588aadbaf9928715fbfe37d7917bd623deb929ec8e7268a6f428ec685770e49 answers_sha256=839249806f1de0320665ad7ea16a9b8bb900de130fe1881be4079d364337567c unknown_commands=0
2026-12-03 15:47:58 UTC  DONE  all conditions hold
```
