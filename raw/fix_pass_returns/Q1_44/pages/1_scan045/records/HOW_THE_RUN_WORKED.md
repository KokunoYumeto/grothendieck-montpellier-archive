# How the run worked: Q1_44_1_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_44_1_045

Page: cote 1, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: X02 (none (G02 x0.73)).

## The log

```
2026-12-02 08:23:20 UTC  PLACES  places=22 pictures=4 his=5 placed_by_map=28
2026-12-02 08:25:14 UTC  CROP  P02 P02_c01.jpg scan_box=904,319,1057,388 size=700x316
2026-12-02 08:25:14 UTC  CROP  P02 P02_c02.jpg scan_box=1140,297,1310,393 size=700x395
2026-12-02 08:25:14 UTC  CROP  P03 P03_c01.jpg scan_box=1447,313,1609,384 size=700x307
2026-12-02 08:25:15 UTC  CROP  P06 P06_c01.jpg scan_box=1460,592,1670,670 size=700x260
2026-12-02 08:25:15 UTC  CROP  P07 P07_c01.jpg scan_box=640,658,1142,740 size=700x114
2026-12-02 08:25:15 UTC  CROP  P10 P10_c01.jpg scan_box=496,928,646,979 size=700x238
2026-12-02 08:25:15 UTC  CROP  P11 P11_c01.jpg scan_box=931,994,1285,1061 size=700x132
2026-12-02 08:25:15 UTC  CROP  P12 P12_c01.jpg scan_box=604,1064,774,1136 size=700x296
2026-12-02 08:25:15 UTC  CROP  P13 P13_c01.jpg scan_box=792,1070,919,1135 size=700x358
2026-12-02 08:25:15 UTC  CROP  P14 P14_c01.jpg scan_box=1100,1075,1250,1149 size=700x345
2026-12-02 08:25:16 UTC  CROP  P15 P15_c01.jpg scan_box=931,1140,1055,1202 size=700x350
2026-12-02 08:25:16 UTC  CROP  P16 P16_c01.jpg scan_box=351,1194,1234,1293 size=700x78
2026-12-02 08:25:16 UTC  CROP  P17 P17_c01.jpg scan_box=366,1279,539,1348 size=700x279
2026-12-02 08:25:16 UTC  CROP  P19 P19_c01.jpg scan_box=1069,1424,1683,1519 size=700x108
2026-12-02 08:25:16 UTC  CROP  P20 P20_c01.jpg scan_box=957,1499,1309,1618 size=700x237
2026-12-02 08:25:16 UTC  CROP  P21 P21_c01.jpg scan_box=1275,1602,1676,1720 size=700x206
2026-12-02 08:25:17 UTC  CROP  P22 P22_c01.jpg scan_box=398,1804,492,1859 size=700x410
2026-12-02 08:25:17 UTC  CROP  P24 P24_c01.jpg scan_box=1024,1804,1149,1867 size=700x353
2026-12-02 08:25:17 UTC  CROP  P25 P25_c01.jpg scan_box=414,1886,695,1939 size=700x132
2026-12-02 08:25:17 UTC  CROP  P27 P27_c01.jpg scan_box=778,2059,1180,2121 size=700x108
2026-12-02 08:25:17 UTC  CROP  P28 P28_c01.jpg scan_box=1195,2058,1439,2119 size=700x175
2026-12-02 08:25:17 UTC  CROP  P29 P29_c01.jpg scan_box=15,19,320,558 size=396x700 on=page.jpg
2026-12-02 08:25:17 UTC  CROP  P29 P29_c02.jpg scan_box=19,542,328,1009 size=463x700 on=page.jpg
2026-12-02 08:25:18 UTC  CROP  P29 P29_c03.jpg scan_box=15,985,324,1513 size=410x700 on=page.jpg
2026-12-02 08:25:18 UTC  CROP  P30 P30_c01.jpg scan_box=38,1543,427,1933 size=698x700 on=page.jpg
2026-12-02 08:25:18 UTC  CROP  P30 P30_c02.jpg scan_box=49,1795,439,2078 size=700x508 on=page.jpg
2026-12-02 08:27:18 UTC  READINGS  places=22 letters=42 seen_sha256=96c3d2283557978b42b40db030215f45c875f1d26fb0c4ce6b3c3f830d5df283
2026-12-02 08:27:59 UTC  CROP  X01 X01_c01.jpg scan_box=255,19,1526,115 size=700x53 on=page.jpg
2026-12-02 08:32:24 UTC  APPLY  places=22 changed=12 page_sha256=34c81ca87a889a2246da6570882932f4300a6c4611fb35546115fb974527b5ff answers_sha256=c3db8d91aa1f383b303d2a6713151dac7d1b924ff54c2d554c4d9810ab6c44fd unknown_commands=0
2026-12-02 08:32:24 UTC  DONE  all conditions hold
2026-12-02 08:59:49 UTC  DONE  all conditions hold
```
