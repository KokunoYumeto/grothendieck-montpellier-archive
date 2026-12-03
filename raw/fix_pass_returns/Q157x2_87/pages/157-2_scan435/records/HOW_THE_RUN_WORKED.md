# How the run worked: Q157x2_87_157-2_435

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_87_157-2_435

Page: cote 157-2, scan 435. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:56 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=24
2026-12-03 15:49:23 UTC  CROP  P01 P01_c01.jpg scan_box=666,158,839,210 size=700x210
2026-12-03 15:49:24 UTC  CROP  P02 P02_c01.jpg scan_box=684,249,803,299 size=700x294
2026-12-03 15:49:24 UTC  CROP  P04 P04_c01.jpg scan_box=220,782,537,859 size=700x170
2026-12-03 15:49:25 UTC  CROP  P05 P05_c01.jpg scan_box=826,781,1055,864 size=700x254
2026-12-03 15:49:26 UTC  CROP  P09 P09_c01.jpg scan_box=206,1175,637,1242 size=700x109
2026-12-03 15:49:26 UTC  CROP  P10 P10_c01.jpg scan_box=626,1164,887,1268 size=700x279
2026-12-03 15:49:27 UTC  CROP  P10 P10_c02.jpg scan_box=1273,1114,1649,1235 size=700x225
2026-12-03 15:49:27 UTC  CROP  P13 P13_c01.jpg scan_box=1157,1245,1297,1316 size=700x355
2026-12-03 15:49:28 UTC  CROP  P14 P14_c01.jpg scan_box=1107,1328,1326,1420 size=700x294
2026-12-03 15:49:29 UTC  CROP  P17 P17_c01.jpg scan_box=1232,1414,1471,1534 size=700x351
2026-12-03 15:49:29 UTC  CROP  P18 P18_c01.jpg scan_box=1218,1807,1293,1887 size=656x700
2026-12-03 15:49:30 UTC  CROP  P19 P19_c01.jpg scan_box=1317,1822,1381,1887 size=689x700
2026-12-03 15:49:31 UTC  CROP  P20 P20_c01.jpg scan_box=1154,1917,1533,1994 size=700x142
2026-12-03 15:49:32 UTC  CROP  P21 P21_c01.jpg scan_box=1416,2046,1623,2129 size=700x281
2026-12-03 15:49:32 UTC  CROP  P23 P23_c01.jpg scan_box=344,2245,469,2309 size=700x358
2026-12-03 15:49:33 UTC  CROP  P24 P24_c01.jpg scan_box=584,2247,744,2306 size=700x258
2026-12-03 15:49:34 UTC  CROP  P25 P25_c01.jpg scan_box=115,1024,578,1400 size=700x568 on=page.jpg
2026-12-03 15:50:58 UTC  CROP  P25 P25_c02.jpg scan_box=227,1172,351,1296 size=700x700 on=page.jpg
2026-12-03 15:50:58 UTC  CROP  P04 P04_c02.jpg scan_box=474,794,535,836 size=700x482
2026-12-03 15:50:59 UTC  CROP  X01 X01_c01.jpg scan_box=755,1508,895,1558 size=700x250 on=G03
2026-12-03 15:52:14 UTC  READINGS  places=16 letters=16 seen_sha256=d85b92e28c99f977ee7f80eeff9330b9d59c58f5f629b96c102de3ee21eecdf5
2026-12-03 15:53:49 UTC  CROP  X02 X02_c01.jpg scan_box=1314,2198,1669,2298 size=700x197 on=G04
2026-12-03 15:56:41 UTC  APPLY  places=16 changed=14 page_sha256=281b3f9ec4befe0fb679ccb7faf208535e2f706692ea02bce05b3c0de57d3168 answers_sha256=039ffe1113032b4d32c35860d4e30172a253babcb45f8809fb20ad13836002f5 unknown_commands=0
2026-12-03 15:56:41 UTC  DONE  all conditions hold
```
