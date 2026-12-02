# How the run worked: Q18_04_18_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_04_18_057

Page: cote 18, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:27:47 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=19
2026-12-02 12:29:13 UTC  CROP  P01 P01_c01.jpg scan_box=940,172,1204,268 size=700x255
2026-12-02 12:29:14 UTC  CROP  P03 P03_c01.jpg scan_box=453,405,654,493 size=700x306
2026-12-02 12:29:14 UTC  CROP  P04 P04_c01.jpg scan_box=1217,378,1403,482 size=700x391
2026-12-02 12:29:15 UTC  CROP  P05 P05_c01.jpg scan_box=623,514,721,582 size=700x486
2026-12-02 12:29:16 UTC  CROP  P07 P07_c01.jpg scan_box=932,594,1050,678 size=700x498
2026-12-02 12:29:16 UTC  CROP  P08 P08_c01.jpg scan_box=641,788,870,887 size=700x303
2026-12-02 12:29:17 UTC  CROP  P09 P09_c01.jpg scan_box=312,916,965,1017 size=700x108
2026-12-02 12:29:17 UTC  CROP  P10 P10_c01.jpg scan_box=998,890,1120,957 size=700x384
2026-12-02 12:29:41 UTC  CROP  P12 P12_c01.jpg scan_box=1284,965,1513,1066 size=700x309
2026-12-02 12:30:35 UTC  CROP  P14 P14_c01.jpg scan_box=624,1244,1107,1371 size=700x184
2026-12-02 12:30:36 UTC  CROP  P14 P14_c02.jpg scan_box=1129,1246,1408,1372 size=700x316
2026-12-02 12:30:36 UTC  CROP  P14 P14_c03.jpg scan_box=1451,1228,1677,1345 size=700x362
2026-12-02 12:30:37 UTC  CROP  P15 P15_c01.jpg scan_box=316,1478,423,1556 size=700x510
2026-12-02 12:30:37 UTC  CROP  P16 P16_c01.jpg scan_box=320,1650,648,1765 size=700x245
2026-12-02 12:30:38 UTC  CROP  P16 P16_c02.jpg scan_box=656,1532,1086,1657 size=700x203
2026-12-02 12:30:38 UTC  CROP  P16 P16_c03.jpg scan_box=798,1673,1294,1778 size=700x148
2026-12-02 12:30:39 UTC  CROP  P17 P17_c01.jpg scan_box=954,1887,1147,1998 size=700x403
2026-12-02 12:30:39 UTC  CROP  P17 P17_c02.jpg scan_box=717,1917,950,2015 size=700x294
2026-12-02 12:30:40 UTC  CROP  P18 P18_c01.jpg scan_box=574,1985,724,2046 size=700x285
2026-12-02 12:30:40 UTC  CROP  P19 P19_c01.jpg scan_box=940,2005,1239,2086 size=700x190
2026-12-02 12:30:41 UTC  CROP  P20 P20_c01.jpg scan_box=1155,1369,1671,1518 size=700x202 on=G03
2026-12-02 12:32:05 UTC  CROP  P06 P06_c01.jpg scan_box=737,504,1180,578 size=700x117
2026-12-02 12:32:05 UTC  CROP  P20 P20_c02.jpg scan_box=1177,1412,1661,1535 size=700x178 on=G04
2026-12-02 12:32:58 UTC  READINGS  places=19 letters=37 seen_sha256=c6742095375691f9ce8e65c6384d7c4b23ccab830f9bb976785e926c2e8abcb6
2026-12-02 12:34:47 UTC  CROP  P20 P20_c03.jpg scan_box=1290,1347,1439,1440 size=700x437 on=G04
2026-12-02 12:34:48 UTC  CROP  X01 X01_c01.jpg scan_box=620,514,720,586 size=700x504 on=G01
2026-12-02 12:37:21 UTC  APPLY  places=19 changed=8 page_sha256=aaf03bc3ace11f895de2bf61d2145fa09d87685a8d9f064aaf1a2a84e69eccf0 answers_sha256=eaf6781fc88c7174cc61b2fa7312ab339e6a5531239d110319375eff4161aae7 unknown_commands=2
2026-12-02 12:37:21 UTC  DONE  all conditions hold
2026-12-02 12:48:19 UTC  DONE  all conditions hold
```
