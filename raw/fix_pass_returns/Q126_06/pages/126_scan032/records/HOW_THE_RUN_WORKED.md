# How the run worked: Q126_06_126_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_06_126_032

Page: cote 126, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 10 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:55 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=36
2026-12-02 11:33:41 UTC  CROP  P03 P03_c01.jpg scan_box=437,196,639,290 size=700x326
2026-12-02 11:33:41 UTC  CROP  P04 P04_c01.jpg scan_box=1262,250,1448,314 size=700x241
2026-12-02 11:33:41 UTC  CROP  P06 P06_c01.jpg scan_box=722,293,1233,382 size=700x122
2026-12-02 11:33:41 UTC  CROP  P07 P07_c01.jpg scan_box=530,393,896,476 size=700x159
2026-12-02 11:33:42 UTC  CROP  P08 P08_c01.jpg scan_box=820,461,1212,542 size=700x145
2026-12-02 11:33:42 UTC  CROP  P08 P08_c02.jpg scan_box=1161,435,1630,529 size=700x140
2026-12-02 11:33:42 UTC  CROP  P09 P09_c01.jpg scan_box=1135,497,1321,579 size=700x309
2026-12-02 11:33:43 UTC  CROP  P10 P10_c01.jpg scan_box=340,609,829,699 size=700x129
2026-12-02 11:33:43 UTC  CROP  P11 P11_c01.jpg scan_box=1049,740,1133,799 size=700x492
2026-12-02 11:33:43 UTC  CROP  P13 P13_c01.jpg scan_box=696,833,817,903 size=700x405
2026-12-02 11:33:43 UTC  CROP  P14 P14_c01.jpg scan_box=506,1063,877,1228 size=700x311 on=G03
2026-12-02 11:33:43 UTC  CROP  P14 P14_c02.jpg scan_box=528,942,821,1023 size=700x194 on=G03
2026-12-02 11:33:44 UTC  CROP  P15 P15_c01.jpg scan_box=949,912,1600,1019 size=700x115
2026-12-02 11:34:10 UTC  CROP  P19 P19_c01.jpg scan_box=305,1488,432,1553 size=700x358
2026-12-02 11:34:11 UTC  CROP  P23 P23_c01.jpg scan_box=977,1583,1138,1662 size=700x343
2026-12-02 11:34:11 UTC  CROP  P26 P26_c01.jpg scan_box=1303,1658,1643,1736 size=700x161
2026-12-02 11:34:11 UTC  CROP  P27 P27_c01.jpg scan_box=1101,1770,1241,1847 size=700x385
2026-12-02 11:34:11 UTC  CROP  P28 P28_c01.jpg scan_box=1266,1762,1631,1846 size=700x161
2026-12-02 11:34:11 UTC  CROP  P30 P30_c01.jpg scan_box=688,1859,1215,1967 size=700x143
2026-12-02 11:34:11 UTC  CROP  P33 P33_c01.jpg scan_box=371,2087,593,2144 size=700x180
2026-12-02 11:34:11 UTC  CROP  P34 P34_c01.jpg scan_box=893,2086,1050,2139 size=700x236
2026-12-02 11:34:12 UTC  CROP  P36 P36_c01.jpg scan_box=1415,2073,1645,2144 size=700x216
2026-12-02 11:34:12 UTC  CROP  P37 P37_c01.jpg scan_box=50,243,296,458 size=700x612 on=G01
2026-12-02 11:35:48 UTC  READINGS  places=27 letters=51 seen_sha256=9ce9eb37deb655782fde5d298663c523b892c306fd8cc43a65e274332ce3ee13
2026-12-02 11:38:13 UTC  CROP  P10 P10_c02.jpg scan_box=523,609,678,708 size=700x447
2026-12-02 11:38:13 UTC  CROP  P14 P14_c03.jpg scan_box=516,1157,626,1230 size=700x465 on=G03
2026-12-02 11:38:13 UTC  CROP  P18 P18_c01.jpg scan_box=1157,1356,1294,1431 size=700x383
2026-12-02 11:41:44 UTC  APPLY  places=27 changed=9 page_sha256=1ca650d6164073f6f49d0e0645295802123b059902863be864bd5904aea51d50 answers_sha256=f885819278bb8bcf1bf4b0c02fa92b2a2714fee2b8d84c9db7652d40d88769ea unknown_commands=0
2026-12-02 11:41:44 UTC  DONE  all conditions hold
2026-12-02 12:06:01 UTC  DONE  all conditions hold
```
