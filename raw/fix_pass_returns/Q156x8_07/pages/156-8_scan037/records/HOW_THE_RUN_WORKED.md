# How the run worked: Q156x8_07_156-8_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_07_156-8_037

Page: cote 156-8, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 13:19:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:14:32 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=28
2026-12-03 13:15:40 UTC  CROP  P01 P01_c01.jpg scan_box=263,86,929,223 size=700x144
2026-12-03 13:15:40 UTC  CROP  P04 P04_c01.jpg scan_box=318,552,1010,644 size=700x93
2026-12-03 13:15:40 UTC  CROP  P05 P05_c01.jpg scan_box=1330,545,1642,642 size=700x218
2026-12-03 13:15:40 UTC  CROP  P07 P07_c01.jpg scan_box=482,840,617,905 size=700x337
2026-12-03 13:15:40 UTC  CROP  P08 P08_c01.jpg scan_box=1134,831,1578,922 size=700x143
2026-12-03 13:15:40 UTC  CROP  P09 P09_c01.jpg scan_box=491,960,567,1023 size=700x580
2026-12-03 13:15:41 UTC  CROP  P10 P10_c01.jpg scan_box=598,998,865,1069 size=700x186
2026-12-03 13:15:41 UTC  CROP  P12 P12_c01.jpg scan_box=1179,956,1377,1040 size=700x297
2026-12-03 13:15:41 UTC  CROP  P13 P13_c01.jpg scan_box=585,1052,1113,1202 size=700x199
2026-12-03 13:15:41 UTC  CROP  P14 P14_c01.jpg scan_box=637,1229,799,1288 size=700x255
2026-12-03 13:15:41 UTC  CROP  P15 P15_c01.jpg scan_box=671,1279,790,1373 size=700x553
2026-12-03 13:15:41 UTC  CROP  P16 P16_c01.jpg scan_box=826,1330,1455,1427 size=700x108
2026-12-03 13:15:41 UTC  CROP  P20 P20_c01.jpg scan_box=585,1607,1103,1766 size=700x215
2026-12-03 13:15:42 UTC  CROP  P20 P20_c02.jpg scan_box=598,1748,1104,1938 size=700x263
2026-12-03 13:15:42 UTC  CROP  P21 P21_c01.jpg scan_box=629,1938,690,2021 size=514x700
2026-12-03 13:15:42 UTC  CROP  P22 P22_c01.jpg scan_box=1301,1915,1433,1988 size=700x387
2026-12-03 13:15:42 UTC  CROP  P23 P23_c01.jpg scan_box=1367,1987,1503,2053 size=700x340
2026-12-03 13:15:42 UTC  CROP  P24 P24_c01.jpg scan_box=1143,2043,1321,2131 size=700x346
2026-12-03 13:15:42 UTC  CROP  P25 P25_c01.jpg scan_box=1357,2043,1443,2119 size=700x619
2026-12-03 13:15:42 UTC  CROP  P26 P26_c01.jpg scan_box=615,2149,823,2243 size=700x316
2026-12-03 13:15:43 UTC  CROP  P27 P27_c01.jpg scan_box=1067,2127,1148,2204 size=700x665
2026-12-03 13:15:43 UTC  CROP  P29 P29_c01.jpg scan_box=17,308,395,640 size=700x615
2026-12-03 13:15:43 UTC  CROP  P30 P30_c01.jpg scan_box=1208,1664,1642,1872 size=700x335 on=G05
2026-12-03 13:16:34 UTC  CROP  P04 P04_c02.jpg scan_box=1280,500,1658,583 size=700x154
2026-12-03 13:16:34 UTC  CROP  P27 P27_c02.jpg scan_box=1142,2107,1235,2191 size=700x632
2026-12-03 13:17:17 UTC  READINGS  places=22 letters=42 seen_sha256=00f7cfbe5f6980f03089a45153675dfd6d3b59647f66f7c82350b49dd2a1686a
2026-12-03 13:19:33 UTC  APPLY  places=22 changed=12 page_sha256=ba152760711b38d8552f5ee779e92eb02919b916d748f59fab4f5b00d54ca331 answers_sha256=88eeda3e864aa17d5822627bd2049d9774d06ce551e19291754c34dfa64ba942 unknown_commands=0
2026-12-03 13:19:33 UTC  DONE  all conditions hold
```
