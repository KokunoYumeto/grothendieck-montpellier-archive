# How the run worked: Q126_02_126_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_02_126_007

Page: cote 126, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:30:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:35 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=27
2026-12-02 12:00:11 UTC  CROP  P01 P01_c01.jpg scan_box=708,88,852,159 size=700x345
2026-12-02 12:00:11 UTC  CROP  P03 P03_c01.jpg scan_box=1371,110,1471,175 size=700x455
2026-12-02 12:00:11 UTC  CROP  P05 P05_c01.jpg scan_box=842,308,930,371 size=700x501
2026-12-02 12:00:11 UTC  CROP  P08 P08_c01.jpg scan_box=920,520,1188,617 size=700x253
2026-12-02 12:00:11 UTC  CROP  P08 P08_c02.jpg scan_box=1258,529,1600,624 size=700x194
2026-12-02 12:00:12 UTC  CROP  P08 P08_c03.jpg scan_box=1013,608,1434,686 size=700x130
2026-12-02 12:00:12 UTC  CROP  P10 P10_c01.jpg scan_box=1122,659,1252,719 size=700x323
2026-12-02 12:00:12 UTC  CROP  P12 P12_c01.jpg scan_box=933,724,1446,782 size=700x79
2026-12-02 12:00:12 UTC  CROP  P13 P13_c01.jpg scan_box=1069,774,1186,882 size=700x646
2026-12-02 12:00:12 UTC  CROP  P16 P16_c01.jpg scan_box=996,1142,1344,1251 size=700x219
2026-12-02 12:00:13 UTC  CROP  P18 P18_c01.jpg scan_box=81,1080,489,1439 size=700x616
2026-12-02 12:00:13 UTC  CROP  P18 P18_c02.jpg scan_box=485,1157,769,1355 size=700x488
2026-12-02 12:00:13 UTC  CROP  P19 P19_c01.jpg scan_box=913,1279,1154,1359 size=700x232
2026-12-02 12:00:13 UTC  CROP  P20 P20_c01.jpg scan_box=1263,1370,1688,1498 size=700x211
2026-12-02 12:00:13 UTC  CROP  P21 P21_c01.jpg scan_box=737,1607,985,1694 size=700x246
2026-12-02 12:00:14 UTC  CROP  P21 P21_c02.jpg scan_box=1009,1598,1335,1708 size=700x236
2026-12-02 12:00:14 UTC  CROP  P22 P22_c01.jpg scan_box=1066,1708,1631,1790 size=700x102
2026-12-02 12:00:14 UTC  CROP  P23 P23_c01.jpg scan_box=376,1810,773,1899 size=700x157
2026-12-02 12:00:14 UTC  CROP  P25 P25_c01.jpg scan_box=388,1930,815,2011 size=700x133
2026-12-02 12:00:15 UTC  CROP  P26 P26_c01.jpg scan_box=1110,1898,1534,1996 size=700x162
2026-12-02 12:00:15 UTC  CROP  P27 P27_c01.jpg scan_box=810,2000,1297,2093 size=700x134
2026-12-02 12:01:30 UTC  CROP  P20 P20_c02.jpg scan_box=1260,1376,1328,1471 size=501x700
2026-12-02 12:01:30 UTC  CROP  P27 P27_c02.jpg scan_box=1171,1999,1285,2094 size=700x583
2026-12-02 12:01:31 UTC  CROP  P14 P14_c01.jpg scan_box=1188,902,1392,997 size=700x326
2026-12-02 12:02:07 UTC  READINGS  places=19 letters=37 seen_sha256=62ca43f0708cdcd37db946013bd6e0549ff0211aef831124b0fe6818f282096c
2026-12-02 12:05:44 UTC  APPLY  places=19 changed=12 page_sha256=a5ed0d113f99acb79d9b272b9d8c71cdf15f1758e3ae0e5039477e605b220f9f answers_sha256=213e6f5113fd0725915f0f0fe7c7433d7ab581c9c8d4fb47acdbc72ddfe27344 unknown_commands=0
2026-12-02 12:05:44 UTC  DONE  all conditions hold
2026-12-02 12:30:10 UTC  APPLY  places=19 changed=12 page_sha256=a5ed0d113f99acb79d9b272b9d8c71cdf15f1758e3ae0e5039477e605b220f9f answers_sha256=d70e9257dd41df4efc93a48080de066c7105ca00584b5cc0f2fcfa6538544daf unknown_commands=0
2026-12-02 12:30:10 UTC  DONE  all conditions hold
2026-12-02 12:30:49 UTC  DONE  all conditions hold
```
