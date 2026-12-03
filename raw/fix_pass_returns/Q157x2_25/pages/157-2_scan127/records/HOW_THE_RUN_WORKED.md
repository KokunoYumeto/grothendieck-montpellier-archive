# How the run worked: Q157x2_25_157-2_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_25_157-2_127

Page: cote 157-2, scan 127. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:46 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=30
2026-12-03 15:46:05 UTC  CROP  P03 P03_c01.jpg scan_box=771,212,1106,301 size=700x186
2026-12-03 15:46:05 UTC  CROP  P07 P07_c01.jpg scan_box=486,650,1146,751 size=700x107 on=G03
2026-12-03 15:46:05 UTC  CROP  P11 P11_c01.jpg scan_box=598,961,670,1050 size=566x700
2026-12-03 15:46:06 UTC  CROP  P12 P12_c01.jpg scan_box=689,1056,913,1158 size=700x319
2026-12-03 15:46:06 UTC  CROP  P12 P12_c02.jpg scan_box=985,1151,1323,1404 size=700x524
2026-12-03 15:46:06 UTC  CROP  P13 P13_c01.jpg scan_box=666,1459,771,1572 size=650x700
2026-12-03 15:46:06 UTC  CROP  P15 P15_c01.jpg scan_box=801,1677,921,1785 size=700x630
2026-12-03 15:46:07 UTC  CROP  P18 P18_c01.jpg scan_box=1361,1796,1665,1909 size=700x260
2026-12-03 15:46:07 UTC  CROP  P19 P19_c01.jpg scan_box=640,1966,715,2070 size=505x700
2026-12-03 15:46:07 UTC  CROP  P20 P20_c01.jpg scan_box=724,1966,785,2062 size=445x700
2026-12-03 15:46:07 UTC  CROP  P21 P21_c01.jpg scan_box=1044,1926,1129,2023 size=613x700
2026-12-03 15:46:08 UTC  CROP  P22 P22_c01.jpg scan_box=1139,1926,1195,2033 size=366x700
2026-12-03 15:46:08 UTC  CROP  P23 P23_c01.jpg scan_box=1189,1929,1250,2029 size=427x700
2026-12-03 15:46:08 UTC  CROP  P24 P24_c01.jpg scan_box=1304,1958,1356,2042 size=433x700
2026-12-03 15:46:08 UTC  CROP  P25 P25_c01.jpg scan_box=1386,1896,1462,1980 size=633x700
2026-12-03 15:46:09 UTC  CROP  P26 P26_c01.jpg scan_box=278,2076,579,2168 size=700x214
2026-12-03 15:46:09 UTC  CROP  P27 P27_c01.jpg scan_box=589,2063,737,2146 size=700x393
2026-12-03 15:46:09 UTC  CROP  P28 P28_c01.jpg scan_box=713,2148,770,2211 size=633x700
2026-12-03 15:48:10 UTC  READINGS  places=17 letters=17 seen_sha256=a22217f41daae7df8a624aa5563998d37b9af74ca17289584e5645d42d474d76
2026-12-03 15:50:42 UTC  CROP  X01 X01_c01.jpg scan_box=1071,146,1179,213 size=700x434 on=G02
2026-12-03 15:50:42 UTC  CROP  P08 P08_c01.jpg scan_box=1185,628,1326,719 size=700x452 on=G03
2026-12-03 15:50:43 UTC  CROP  P17 P17_c01.jpg scan_box=952,1854,1031,1971 size=473x700 on=G05
2026-12-03 15:54:33 UTC  APPLY  places=17 changed=9 page_sha256=431aeffe431f6d12cb9b94f0f00fed98d5ba6e4dd71242e0b0ee1ba87a9a5d95 answers_sha256=61b5f1657e2fc8661266d7e244a77860eb1dee076250e447c22cd5e92c27b033 unknown_commands=0
2026-12-03 15:54:33 UTC  DONE  all conditions hold
2026-12-03 15:55:29 UTC  DONE  all conditions hold
```
