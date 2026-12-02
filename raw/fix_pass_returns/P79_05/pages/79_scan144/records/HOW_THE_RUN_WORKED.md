# How the run worked: P79_05_79_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_05_79_144

Page: cote 79, scan 144. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:38:44 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-01 18:40:02 UTC  CROP  P01 P01_c01.jpg scan_box=905,52,1035,146 size=700x506
2026-12-01 18:40:03 UTC  CROP  P03 P03_c01.jpg scan_box=953,404,1182,488 size=700x257
2026-12-01 18:40:03 UTC  CROP  P06 P06_c01.jpg scan_box=584,792,1013,888 size=700x157
2026-12-01 18:40:03 UTC  CROP  P08 P08_c01.jpg scan_box=849,958,984,1034 size=700x394
2026-12-01 18:40:04 UTC  CROP  P09 P09_c01.jpg scan_box=974,940,1340,1026 size=700x164
2026-12-01 18:40:04 UTC  CROP  P10 P10_c01.jpg scan_box=241,1043,361,1165 size=689x700
2026-12-01 18:40:04 UTC  CROP  P11 P11_c01.jpg scan_box=1036,1006,1146,1108 size=700x649
2026-12-01 18:40:05 UTC  CROP  P13 P13_c01.jpg scan_box=559,1276,952,1354 size=700x139
2026-12-01 18:40:05 UTC  CROP  P13 P13_c02.jpg scan_box=555,1363,1170,1464 size=700x115
2026-12-01 18:40:05 UTC  CROP  P14 P14_c01.jpg scan_box=1069,1463,1660,1604 size=700x167
2026-12-01 18:40:06 UTC  CROP  P15 P15_c01.jpg scan_box=547,1639,880,1794 size=700x326
2026-12-01 18:40:06 UTC  CROP  P15 P15_c02.jpg scan_box=1319,1724,1612,1802 size=700x186
2026-12-01 18:40:07 UTC  CROP  P16 P16_c01.jpg scan_box=857,1775,1239,1884 size=700x200
2026-12-01 18:40:07 UTC  CROP  P17 P17_c01.jpg scan_box=793,1877,1208,1972 size=700x160
2026-12-01 18:40:07 UTC  CROP  P18 P18_c01.jpg scan_box=1058,1940,1272,2046 size=700x347
2026-12-01 18:40:07 UTC  CROP  P19 P19_c01.jpg scan_box=1290,1948,1588,2044 size=700x226
2026-12-01 18:40:08 UTC  CROP  P20 P20_c01.jpg scan_box=1561,1882,1664,1966 size=700x571
2026-12-01 18:40:08 UTC  CROP  P21 P21_c01.jpg scan_box=582,2065,1021,2192 size=700x203
2026-12-01 18:40:08 UTC  CROP  P22 P22_c01.jpg scan_box=665,2174,743,2231 size=700x512
2026-12-01 18:40:09 UTC  CROP  P24 P24_c01.jpg scan_box=918,2155,1115,2225 size=700x249
2026-12-01 18:40:09 UTC  CROP  P25 P25_c01.jpg scan_box=656,2221,1042,2317 size=700x174
2026-12-01 18:40:09 UTC  CROP  P26 P26_c01.jpg scan_box=3,3,496,455 size=700x642 on=page.jpg
2026-12-01 18:40:10 UTC  CROP  P26 P26_c02.jpg scan_box=3,335,480,811 size=700x699 on=page.jpg
2026-12-01 18:41:45 UTC  CROP  P17 P17_c02.jpg scan_box=788,1886,918,1975 size=700x479
2026-12-01 18:41:46 UTC  CROP  P26 P26_c03.jpg scan_box=259,183,488,459 size=581x700 on=page.jpg
2026-12-01 18:42:48 UTC  READINGS  places=21 letters=42 seen_sha256=e2a87b6b2ca1ff03aa10c950cc4a922ebd128716b30723a6c61bce30a60aef53
2026-12-01 18:43:28 UTC  CROP  P25 P25_c02.jpg scan_box=967,2176,1054,2269 size=655x700
2026-12-02 08:05:15 UTC  APPLY  places=21 changed=7 page_sha256=c50ffbfa0ce12fc3700852076017459aaaa4b837725a89f6027d46d6a912d4e2 answers_sha256=a56f5f6e56288fef117f82cacf1037e2cb2efa403efb7d367c4fc61cd491267c unknown_commands=0
2026-12-02 08:05:15 UTC  DONE  all conditions hold
2026-12-02 08:32:04 UTC  DONE  all conditions hold
2026-12-02 08:37:08 UTC  DONE  all conditions hold
```
