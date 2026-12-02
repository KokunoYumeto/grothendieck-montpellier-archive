# How the run worked: Q27_05_27_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_05_27_030

Page: cote 27, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:25 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=13
2026-12-02 12:45:13 UTC  CROP  P07 P07_c01.jpg scan_box=934,1708,1292,2027 size=700x624
2026-12-02 12:45:14 UTC  CROP  P07 P07_c02.jpg scan_box=1312,1706,1589,2127 size=461x700
2026-12-02 12:45:14 UTC  CROP  P01 P01_c01.jpg scan_box=650,92,783,167 size=700x395
2026-12-02 12:45:14 UTC  CROP  P02 P02_c01.jpg scan_box=273,286,629,448 size=700x319
2026-12-02 12:45:14 UTC  CROP  P02 P02_c02.jpg scan_box=857,206,1117,401 size=700x525
2026-12-02 12:45:14 UTC  CROP  P03 P03_c01.jpg scan_box=298,486,616,579 size=700x205
2026-12-02 12:45:15 UTC  CROP  P03 P03_c02.jpg scan_box=635,487,863,578 size=700x279
2026-12-02 12:45:15 UTC  CROP  P03 P03_c03.jpg scan_box=546,600,878,691 size=700x192
2026-12-02 12:45:15 UTC  CROP  P04 P04_c01.jpg scan_box=799,838,994,1045 size=659x700
2026-12-02 12:45:15 UTC  CROP  P04 P04_c02.jpg scan_box=1128,892,1332,1090 size=700x679
2026-12-02 12:45:15 UTC  CROP  P05 P05_c01.jpg scan_box=513,1224,901,1342 size=700x213 on=G04
2026-12-02 12:45:16 UTC  CROP  P06 P06_c01.jpg scan_box=261,1317,817,1745 size=700x539
2026-12-02 12:45:16 UTC  CROP  P08 P08_c01.jpg scan_box=51,1658,453,1764 size=700x185
2026-12-02 12:45:16 UTC  CROP  P10 P10_c01.jpg scan_box=418,1931,767,2102 size=700x343
2026-12-02 12:45:16 UTC  CROP  P10 P10_c02.jpg scan_box=803,1936,1084,2065 size=700x321
2026-12-02 12:45:17 UTC  CROP  P11 P11_c01.jpg scan_box=1133,1873,1264,1953 size=700x427
2026-12-02 12:45:17 UTC  CROP  P12 P12_c01.jpg scan_box=1257,1875,1406,1952 size=700x362
2026-12-02 12:45:17 UTC  CROP  P13 P13_c01.jpg scan_box=1133,1948,1200,2014 size=700x690
2026-12-02 12:45:17 UTC  CROP  P14 P14_c01.jpg scan_box=1194,1938,1263,2016 size=619x700
2026-12-02 12:45:17 UTC  CROP  P15 P15_c01.jpg scan_box=1266,1931,1408,2016 size=700x419
2026-12-02 12:45:18 UTC  CROP  P16 P16_c01.jpg scan_box=1139,2003,1202,2078 size=588x700 on=G05
2026-12-02 12:45:18 UTC  CROP  P17 P17_c01.jpg scan_box=1152,2012,1197,2070 size=543x700 on=G05
2026-12-02 12:45:18 UTC  CROP  P18 P18_c01.jpg scan_box=1199,1998,1352,2072 size=700x339 on=G05
2026-12-02 12:45:18 UTC  CROP  P19 P19_c01.jpg scan_box=1149,2066,1202,2116 size=700x660
2026-12-02 12:45:19 UTC  CROP  P20 P20_c01.jpg scan_box=1208,2058,1347,2120 size=700x312
2026-12-02 12:45:19 UTC  CROP  P21 P21_c01.jpg scan_box=1145,2109,1194,2149 size=700x571
2026-12-02 12:45:19 UTC  CROP  P22 P22_c01.jpg scan_box=1189,2106,1237,2150 size=700x642
2026-12-02 12:45:19 UTC  CROP  P23 P23_c01.jpg scan_box=1234,2101,1396,2151 size=700x216
2026-12-02 12:48:43 UTC  READINGS  places=22 letters=44 seen_sha256=72581d69264f4bbef2c7ed9551dce4dd7150c376468b9e695fb85bf8c5492eb8
2026-12-02 12:53:11 UTC  APPLY  places=22 changed=4 page_sha256=ec8f664a5573088beb9cec4600b4175164834d8769494c3068d86909c3c84583 answers_sha256=fe82e7146fb0381ea539169c695614b17b551da99b1c3ca6a5a61edd1895ad75 unknown_commands=0
2026-12-02 12:53:11 UTC  DONE  all conditions hold
2026-12-02 13:09:00 UTC  DONE  all conditions hold
```
