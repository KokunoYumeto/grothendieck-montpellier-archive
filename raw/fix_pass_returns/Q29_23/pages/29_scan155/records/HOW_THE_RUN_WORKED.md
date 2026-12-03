# How the run worked: Q29_23_29_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_23_29_155

Page: cote 29, scan 155. Written by tools/done.py from out/progress.log, 2026-12-03 08:44:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:37:02 UTC  PLACES  places=20 pictures=6 his=3 placed_by_map=23
2026-12-03 08:39:13 UTC  CROP  P01 P01_c01.jpg scan_box=222,88,470,178 size=700x254
2026-12-03 08:39:13 UTC  CROP  P02 P02_c01.jpg scan_box=231,169,412,270 size=700x391
2026-12-03 08:39:14 UTC  CROP  P04 P04_c01.jpg scan_box=1419,160,1642,264 size=700x326
2026-12-03 08:39:14 UTC  CROP  P06 P06_c01.jpg scan_box=1335,375,1588,466 size=700x252
2026-12-03 08:39:14 UTC  CROP  P07 P07_c01.jpg scan_box=666,477,750,575 size=600x700
2026-12-03 08:39:14 UTC  CROP  P08 P08_c01.jpg scan_box=827,463,1057,548 size=700x259
2026-12-03 08:39:14 UTC  CROP  P09 P09_c01.jpg scan_box=1160,461,1590,559 size=700x160
2026-12-03 08:39:14 UTC  CROP  P10 P10_c01.jpg scan_box=965,577,1363,665 size=700x155
2026-12-03 08:39:14 UTC  CROP  P11 P11_c01.jpg scan_box=722,662,1268,779 size=700x150
2026-12-03 08:39:15 UTC  CROP  P13 P13_c01.jpg scan_box=346,959,591,1071 size=700x320
2026-12-03 08:39:15 UTC  CROP  P14 P14_c01.jpg scan_box=875,945,1269,1058 size=700x201
2026-12-03 08:39:15 UTC  CROP  P15 P15_c01.jpg scan_box=107,1281,516,1651 size=700x633 on=page.jpg
2026-12-03 08:39:15 UTC  CROP  P16 P16_c01.jpg scan_box=508,1328,679,1663 size=357x700 on=page.jpg
2026-12-03 08:39:15 UTC  CROP  P17 P17_c01.jpg scan_box=882,1600,1372,1696 size=700x137
2026-12-03 08:39:15 UTC  CROP  P18 P18_c01.jpg scan_box=1355,1775,1677,1863 size=700x191
2026-12-03 08:39:15 UTC  CROP  P19 P19_c01.jpg scan_box=411,1696,910,1874 size=700x250
2026-12-03 08:39:16 UTC  CROP  P20 P20_c01.jpg scan_box=718,1952,871,2042 size=700x412
2026-12-03 08:39:16 UTC  CROP  P21 P21_c01.jpg scan_box=1398,1951,1636,2044 size=700x274
2026-12-03 08:39:16 UTC  CROP  P23 P23_c01.jpg scan_box=1047,2096,1189,2174 size=700x385
2026-12-03 08:39:16 UTC  CROP  P24 P24_c01.jpg scan_box=15,2120,183,2228 size=700x450 on=page.jpg
2026-12-03 08:40:45 UTC  READINGS  places=20 letters=38 seen_sha256=ce8501463637280a1aacdeef15d3b4f8d9676790ded93ac0e6726ab900dd99cc
2026-12-03 08:41:52 UTC  CROP  P17 P17_c02.jpg scan_box=1135,1606,1431,1684 size=700x184
2026-12-03 08:41:52 UTC  CROP  P24 P24_c02.jpg scan_box=170,1285,373,1385 size=700x345 on=page.jpg
2026-12-03 08:43:12 UTC  CROP  X01 X01_c01.jpg scan_box=345,960,555,1071 size=700x370 on=G04
2026-12-03 08:44:34 UTC  APPLY  places=20 changed=11 page_sha256=319aa4dcaef34da96c53bce3f1a823f41346121bd94dedab6d95ac26b5eb592b answers_sha256=c684844b775f2485727f1810e75f4df5cb8151cd892714b41cac1f0f319036e4 unknown_commands=0
2026-12-03 08:44:34 UTC  DONE  all conditions hold
```
