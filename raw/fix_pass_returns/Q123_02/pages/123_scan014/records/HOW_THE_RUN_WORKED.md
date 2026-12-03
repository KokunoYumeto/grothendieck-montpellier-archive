# How the run worked: Q123_02_123_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_02_123_014

Page: cote 123, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 19:23:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:11:35 UTC  PLACES  places=17 pictures=4 his=5 placed_by_map=27
2026-12-03 19:12:21 UTC  CROP  P02 P02_c01.jpg scan_box=253,116,529,275 size=700x403
2026-12-03 19:12:21 UTC  CROP  P02 P02_c02.jpg scan_box=261,252,510,439 size=700x526
2026-12-03 19:12:22 UTC  CROP  P03 P03_c01.jpg scan_box=633,192,1137,255 size=700x88
2026-12-03 19:12:22 UTC  CROP  P04 P04_c01.jpg scan_box=1018,253,1190,316 size=700x256
2026-12-03 19:12:22 UTC  CROP  P06 P06_c01.jpg scan_box=710,461,1245,536 size=700x98
2026-12-03 19:12:22 UTC  CROP  P07 P07_c01.jpg scan_box=458,573,748,637 size=700x154
2026-12-03 19:12:22 UTC  CROP  P07 P07_c02.jpg scan_box=858,555,1173,634 size=700x176
2026-12-03 19:12:22 UTC  CROP  P08 P08_c01.jpg scan_box=1093,624,1261,673 size=700x204
2026-12-03 19:12:22 UTC  CROP  P09 P09_c01.jpg scan_box=1009,712,1092,767 size=700x464
2026-12-03 19:12:23 UTC  CROP  P10 P10_c01.jpg scan_box=256,860,331,936 size=691x700
2026-12-03 19:12:23 UTC  CROP  P12 P12_c01.jpg scan_box=1122,831,1518,903 size=700x127
2026-12-03 19:12:23 UTC  CROP  P13 P13_c01.jpg scan_box=319,929,715,1002 size=700x129
2026-12-03 19:12:23 UTC  CROP  P15 P15_c01.jpg scan_box=1088,902,1232,994 size=700x447
2026-12-03 19:12:23 UTC  CROP  P17 P17_c01.jpg scan_box=582,1102,1186,1197 size=700x110
2026-12-03 19:12:23 UTC  CROP  P19 P19_c01.jpg scan_box=1502,1235,1638,1312 size=700x396
2026-12-03 19:12:24 UTC  CROP  P20 P20_c01.jpg scan_box=1529,1238,1643,1306 size=700x418
2026-12-03 19:12:24 UTC  CROP  P24 P24_c01.jpg scan_box=820,1433,951,1515 size=700x438
2026-12-03 19:12:24 UTC  CROP  P26 P26_c01.jpg scan_box=1423,1409,1642,1487 size=700x249
2026-12-03 19:12:24 UTC  CROP  P27 P27_c01.jpg scan_box=283,1613,397,1708 size=700x583
2026-12-03 19:13:41 UTC  READINGS  places=17 letters=34 seen_sha256=251e03547473f925da77964f10cdc8df8c9c6da17c16f8101238404279c23c29
2026-12-03 19:14:22 UTC  CROP  P04 P04_c02.jpg scan_box=262,484,322,551 size=627x700
2026-12-03 19:14:22 UTC  CROP  P06 P06_c02.jpg scan_box=904,460,1191,529 size=700x168
2026-12-03 19:14:22 UTC  CROP  P13 P13_c02.jpg scan_box=327,945,458,992 size=700x251
2026-12-03 19:14:23 UTC  CROP  P17 P17_c02.jpg scan_box=1407,1096,1615,1172 size=700x256
2026-12-03 19:14:33 UTC  CROP  P13 P13_c03.jpg scan_box=1540,57,1632,111 size=700x411 on=G01
2026-12-03 19:15:28 UTC  APPLY  places=17 changed=6 page_sha256=1c4daef4899298216bd9e38c51b27c8bb6854447e75304851f9cc3b040055272 answers_sha256=4884a74b927545eb21ad3df4dceb120bb6f978bdfaebba52dbdb4a93509ea473 unknown_commands=0
2026-12-03 19:15:28 UTC  DONE  all conditions hold
2026-12-03 19:23:05 UTC  DONE  all conditions hold
```
