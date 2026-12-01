# How the run worked: P78_04_78_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_04_78_018

Page: cote 78, scan 18. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:39:23 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=33
2026-12-01 18:40:21 UTC  CROP  P05 P05_c01.jpg scan_box=772,345,1203,422 size=700x125
2026-12-01 18:40:22 UTC  CROP  P06 P06_c01.jpg scan_box=787,419,879,463 size=700x335
2026-12-01 18:40:22 UTC  CROP  P07 P07_c01.jpg scan_box=916,417,1538,476 size=700x66
2026-12-01 18:40:22 UTC  CROP  P08 P08_c01.jpg scan_box=816,467,1078,542 size=700x200
2026-12-01 18:40:22 UTC  CROP  P10 P10_c01.jpg scan_box=1091,532,1274,597 size=700x249
2026-12-01 18:40:23 UTC  CROP  P14 P14_c01.jpg scan_box=656,512,767,576 size=700x404 on=G02
2026-12-01 18:40:23 UTC  CROP  P15 P15_c01.jpg scan_box=621,660,717,746 size=700x627 on=G02
2026-12-01 18:40:24 UTC  CROP  P16 P16_c01.jpg scan_box=429,388,500,444 size=700x552 on=G01
2026-12-01 18:40:25 UTC  CROP  P17 P17_c01.jpg scan_box=511,471,567,528 size=688x700 on=G02
2026-12-01 18:40:25 UTC  CROP  P18 P18_c01.jpg scan_box=485,598,550,653 size=700x592 on=G02
2026-12-01 18:40:26 UTC  CROP  P19 P19_c01.jpg scan_box=354,643,432,705 size=700x556 on=G02
2026-12-01 18:40:26 UTC  CROP  P20 P20_c01.jpg scan_box=976,785,1220,847 size=700x178
2026-12-01 18:40:27 UTC  CROP  P23 P23_c01.jpg scan_box=924,1014,1176,1091 size=700x214
2026-12-01 18:40:27 UTC  CROP  P25 P25_c01.jpg scan_box=1015,1109,1139,1178 size=700x390
2026-12-01 18:40:27 UTC  CROP  P26 P26_c01.jpg scan_box=776,1214,1054,1308 size=700x237
2026-12-01 18:40:28 UTC  CROP  P29 P29_c01.jpg scan_box=1284,1339,1473,1398 size=700x219
2026-12-01 18:40:28 UTC  CROP  P30 P30_c01.jpg scan_box=518,1405,736,1514 size=700x350
2026-12-01 18:40:28 UTC  CROP  P31 P31_c01.jpg scan_box=444,1504,1218,1582 size=700x71
2026-12-01 18:40:29 UTC  CROP  P34 P34_c01.jpg scan_box=768,1770,1466,1880 size=700x110
2026-12-01 18:40:29 UTC  CROP  P35 P35_c01.jpg scan_box=528,1904,909,1994 size=700x165
2026-12-01 18:40:29 UTC  CROP  P36 P36_c01.jpg scan_box=919,1922,1190,1983 size=700x158
2026-12-01 18:40:30 UTC  CROP  P37 P37_c01.jpg scan_box=1360,1905,1602,2005 size=700x289
2026-12-01 18:40:30 UTC  CROP  P38 P38_c01.jpg scan_box=341,2041,612,2092 size=700x132
2026-12-01 18:40:30 UTC  CROP  P39 P39_c01.jpg scan_box=1364,1980,1487,2117 size=628x700
2026-12-01 18:40:31 UTC  CROP  P39 P39_c02.jpg scan_box=1195,2165,1606,2341 size=700x300 on=page.jpg
2026-12-01 18:41:14 UTC  CROP  P31 P31_c02.jpg scan_box=905,1504,1218,1578 size=700x165
2026-12-01 18:41:15 UTC  CROP  P37 P37_c02.jpg scan_box=1179,1902,1363,1986 size=700x320
2026-12-01 18:41:45 UTC  READINGS  places=24 letters=48 seen_sha256=662c5b1240a3e17f663bbe1fd429399b2fb02f0a4f2ff4f53a9def540bd074a5
2026-12-01 18:44:04 UTC  APPLY  places=24 changed=6 page_sha256=a4b0cc9eb73f7139f604e89de049caf860d85b28d5736f850cba38d0f3c7ab1f answers_sha256=df38dac4c409a01c6bd16bae8cd11b9496fecd48e4757140f4e87800b9ab5ad7 unknown_commands=0
2026-12-01 18:44:05 UTC  DONE  all conditions hold
```
