# How the run worked: Q85_07_85_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_07_85_040

Page: cote 85, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 10:03:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:56:03 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=26
2026-12-02 09:56:53 UTC  CROP  P08 P08_c01.jpg scan_box=1358,609,1446,678 size=700x549
2026-12-02 09:56:53 UTC  CROP  P10 P10_c01.jpg scan_box=1151,684,1591,776 size=700x146
2026-12-02 09:56:54 UTC  CROP  P14 P14_c01.jpg scan_box=307,1210,395,1282 size=700x573
2026-12-02 09:56:54 UTC  CROP  P15 P15_c01.jpg scan_box=898,1307,1136,1373 size=700x194
2026-12-02 09:56:54 UTC  CROP  P16 P16_c01.jpg scan_box=565,1387,860,1462 size=700x178
2026-12-02 09:56:54 UTC  CROP  P17 P17_c01.jpg scan_box=1106,1555,1608,1652 size=700x135
2026-12-02 09:56:54 UTC  CROP  P20 P20_c01.jpg scan_box=1169,1632,1585,1747 size=700x194
2026-12-02 09:56:54 UTC  CROP  P21 P21_c01.jpg scan_box=937,1868,1033,1935 size=700x489
2026-12-02 09:56:55 UTC  CROP  P22 P22_c01.jpg scan_box=995,2017,1310,2100 size=700x184
2026-12-02 09:56:55 UTC  CROP  P24 P24_c01.jpg scan_box=881,2094,1293,2195 size=700x172
2026-12-02 09:56:55 UTC  CROP  P25 P25_c01.jpg scan_box=981,2181,1089,2257 size=700x493
2026-12-02 09:58:13 UTC  READINGS  places=11 letters=22 seen_sha256=06a8a04f99723ecbe85c81b454d1ec0fabc0fd7e43134ac96d0699e3b6e14d31
2026-12-02 09:59:24 UTC  CROP  P10 P10_c02.jpg scan_box=1146,683,1396,748 size=700x182
2026-12-02 09:59:24 UTC  CROP  X01 X01_c01.jpg scan_box=395,335,1063,431 size=700x101 on=page.jpg
2026-12-02 09:59:24 UTC  CROP  X02 X02_c01.jpg scan_box=463,2135,889,2212 size=700x127 on=G05
2026-12-02 10:01:45 UTC  APPLY  places=11 changed=3 page_sha256=4737e23703a5d954345a6ce8af0916d7b7cc54747bcd319a98e4b532a672c4cd answers_sha256=7b2c113e176b319a2e2c37ab738512b95c0168699cfdec2f805911dd4c98e8cd unknown_commands=0
2026-12-02 10:01:45 UTC  DONE  all conditions hold
2026-12-02 10:03:19 UTC  DONE  all conditions hold
```
