# How the run worked: Q161x2_14_161-2_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_14_161-2_112

Page: cote 161-2, scan 112. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 11 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:34 UTC  PLACES  places=36 pictures=5 his=0 placed_by_map=52
2026-12-02 08:37:23 UTC  CROP  P01 P01_c01.jpg scan_box=230,106,383,173 size=700x307
2026-12-02 08:37:24 UTC  CROP  P01 P01_c02.jpg scan_box=1081,99,1138,160 size=654x700
2026-12-02 08:37:24 UTC  CROP  P02 P02_c01.jpg scan_box=283,169,374,262 size=685x700
2026-12-02 08:37:24 UTC  CROP  P03 P03_c01.jpg scan_box=711,178,832,242 size=700x370
2026-12-02 08:37:24 UTC  CROP  P05 P05_c01.jpg scan_box=287,250,496,298 size=700x161
2026-12-02 08:37:24 UTC  CROP  P07 P07_c01.jpg scan_box=1099,296,1218,355 size=700x347
2026-12-02 08:37:24 UTC  CROP  P08 P08_c01.jpg scan_box=568,355,867,413 size=700x136
2026-12-02 08:37:25 UTC  CROP  P10 P10_c01.jpg scan_box=534,419,656,475 size=700x321
2026-12-02 08:37:25 UTC  CROP  P12 P12_c01.jpg scan_box=874,451,1111,506 size=700x162
2026-12-02 08:37:25 UTC  CROP  P15 P15_c01.jpg scan_box=1202,498,1322,557 size=700x344
2026-12-02 08:37:25 UTC  CROP  P18 P18_c01.jpg scan_box=262,616,576,676 size=700x134
2026-12-02 08:37:26 UTC  CROP  P20 P20_c01.jpg scan_box=144,896,405,1001 size=700x282 on=G03
2026-12-02 08:37:26 UTC  CROP  P25 P25_c01.jpg scan_box=698,774,903,834 size=700x205
2026-12-02 08:37:26 UTC  CROP  P26 P26_c01.jpg scan_box=934,820,1130,884 size=700x229
2026-12-02 08:37:26 UTC  CROP  P27 P27_c01.jpg scan_box=696,887,1032,950 size=700x131
2026-12-02 08:37:26 UTC  CROP  P28 P28_c01.jpg scan_box=1140,878,1374,957 size=700x236
2026-12-02 08:37:27 UTC  CROP  P29 P29_c01.jpg scan_box=898,965,1099,1016 size=700x178
2026-12-02 08:37:27 UTC  CROP  P30 P30_c01.jpg scan_box=283,1014,484,1077 size=700x219
2026-12-02 08:37:27 UTC  CROP  P32 P32_c01.jpg scan_box=282,1095,856,1159 size=700x78
2026-12-02 08:37:27 UTC  CROP  P33 P33_c01.jpg scan_box=888,1118,1060,1197 size=700x322
2026-12-02 08:37:27 UTC  CROP  P34 P34_c01.jpg scan_box=1070,1098,1154,1174 size=700x633
2026-12-02 08:37:28 UTC  CROP  P35 P35_c01.jpg scan_box=1152,1131,1313,1193 size=700x270
2026-12-02 08:38:18 UTC  CROP  P35 P35_c02.jpg scan_box=630,1189,811,1264 size=700x290
2026-12-02 08:38:19 UTC  CROP  P37 P37_c01.jpg scan_box=613,1257,670,1330 size=547x700
2026-12-02 08:38:19 UTC  CROP  P38 P38_c01.jpg scan_box=688,1248,859,1322 size=700x303
2026-12-02 08:38:19 UTC  CROP  P42 P42_c01.jpg scan_box=433,1453,515,1539 size=667x700
2026-12-02 08:38:19 UTC  CROP  P43 P43_c01.jpg scan_box=509,1439,887,1516 size=700x143
2026-12-02 08:38:20 UTC  CROP  P44 P44_c01.jpg scan_box=671,1517,884,1588 size=700x233
2026-12-02 08:38:20 UTC  CROP  P45 P45_c01.jpg scan_box=876,1493,1320,1569 size=700x120
2026-12-02 08:38:20 UTC  CROP  P46 P46_c01.jpg scan_box=887,1531,1112,1579 size=700x149
2026-12-02 08:38:20 UTC  CROP  P47 P47_c01.jpg scan_box=403,1585,557,1648 size=700x286
2026-12-02 08:38:20 UTC  CROP  P48 P48_c01.jpg scan_box=290,1597,401,1669 size=700x454
2026-12-02 08:38:21 UTC  CROP  P49 P49_c01.jpg scan_box=758,1585,1018,1649 size=700x172
2026-12-02 08:38:21 UTC  CROP  P50 P50_c01.jpg scan_box=407,1653,830,1739 size=700x142
2026-12-02 08:38:21 UTC  CROP  P51 P51_c01.jpg scan_box=757,1667,908,1752 size=700x394
2026-12-02 08:38:21 UTC  CROP  P52 P52_c01.jpg scan_box=890,1641,1040,1713 size=700x336
2026-12-02 08:38:22 UTC  CROP  P53 P53_c01.jpg scan_box=1149,1647,1236,1719 size=700x579
2026-12-02 08:38:22 UTC  CROP  P54 P54_c01.jpg scan_box=73,1470,293,1753 size=544x700 on=G05
2026-12-02 08:39:43 UTC  CROP  P48 P48_c02.jpg scan_box=578,1591,748,1647 size=700x231
2026-12-02 08:39:43 UTC  CROP  P12 P12_c02.jpg scan_box=251,456,853,510 size=700x63
2026-12-02 08:40:31 UTC  READINGS  places=36 letters=72 seen_sha256=350d2c610abd72b6ca1e2970132b3874bfd7a2b5f02e276dd45f6e21dd3ba7d6
2026-12-02 08:47:47 UTC  APPLY  places=36 changed=14 page_sha256=acca67f46540432fbc715b4c09e3b9ca745076074ff607216755116f15fa60f9 answers_sha256=e32a3e13d885297e84916896b18909ae91cc7531f9d4d85594fbc45222e61fca unknown_commands=0
2026-12-02 08:47:47 UTC  DONE  all conditions hold
2026-12-02 08:48:36 UTC  DONE  all conditions hold
```
