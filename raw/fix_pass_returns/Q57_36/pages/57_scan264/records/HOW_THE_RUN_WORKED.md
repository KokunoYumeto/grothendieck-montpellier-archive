# How the run worked: Q57_36_57_264

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_36_57_264

Page: cote 57, scan 264. Written by tools/done.py from out/progress.log, 2026-12-03 11:54:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:48:32 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=20
2026-12-03 11:49:38 UTC  CROP  P02 P02_c01.jpg scan_box=1252,474,1327,549 size=700x700
2026-12-03 11:49:39 UTC  CROP  P03 P03_c01.jpg scan_box=1365,456,1555,546 size=700x332
2026-12-03 11:49:39 UTC  CROP  P04 P04_c01.jpg scan_box=316,598,582,709 size=700x292
2026-12-03 11:49:39 UTC  CROP  P06 P06_c01.jpg scan_box=1036,596,1222,676 size=700x301
2026-12-03 11:49:40 UTC  CROP  P07 P07_c01.jpg scan_box=648,742,719,840 size=507x700
2026-12-03 11:49:40 UTC  CROP  P09 P09_c01.jpg scan_box=440,940,527,1007 size=700x539
2026-12-03 11:49:40 UTC  CROP  P10 P10_c01.jpg scan_box=676,931,870,1020 size=700x321
2026-12-03 11:49:41 UTC  CROP  P12 P12_c01.jpg scan_box=1211,1016,1307,1088 size=700x525
2026-12-03 11:49:41 UTC  CROP  P13 P13_c01.jpg scan_box=1537,1009,1669,1098 size=700x472
2026-12-03 11:49:42 UTC  CROP  P14 P14_c01.jpg scan_box=1035,1084,1644,1168 size=700x97
2026-12-03 11:49:42 UTC  CROP  P15 P15_c01.jpg scan_box=838,1187,1152,1285 size=700x218
2026-12-03 11:49:43 UTC  CROP  P16 P16_c01.jpg scan_box=1066,1280,1245,1398 size=700x461
2026-12-03 11:49:43 UTC  CROP  P18 P18_c01.jpg scan_box=720,1488,929,1590 size=700x342
2026-12-03 11:49:43 UTC  CROP  P19 P19_c01.jpg scan_box=935,1560,1252,1727 size=700x369
2026-12-03 11:49:44 UTC  CROP  P20 P20_c01.jpg scan_box=499,1826,977,1921 size=700x139
2026-12-03 11:49:44 UTC  CROP  P21 P21_c01.jpg scan_box=34,956,431,1270 size=700x554
2026-12-03 11:49:45 UTC  CROP  P22 P22_c01.jpg scan_box=7,2066,233,2154 size=700x273
2026-12-03 11:51:13 UTC  READINGS  places=17 letters=33 seen_sha256=9257fcb205e8544547da19aeeae5b5d24947dc48fa25eae99eb443fa526a6140
2026-12-03 11:52:24 UTC  CROP  P21 P21_c02.jpg scan_box=118,1040,331,1173 size=700x437 on=G02
2026-12-03 11:52:25 UTC  CROP  P22 P22_c02.jpg scan_box=34,1005,330,1261 size=700x605 on=G02
2026-12-03 11:52:25 UTC  CROP  X01 X01_c01.jpg scan_box=1019,1830,1292,1912 size=700x210 on=G05
2026-12-03 11:54:11 UTC  APPLY  places=17 changed=10 page_sha256=861520c5563000b71136b48994952e9ed385c885908baea309132b49b6acab82 answers_sha256=67183134ca673e49404cc2b8bf76ebc97b835f26c818932f61080b21e55c62c5 unknown_commands=0
2026-12-03 11:54:11 UTC  DONE  all conditions hold
```
