# How the run worked: Q85_08_85_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_08_85_045

Page: cote 85, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:02:01 UTC  PLACES  places=24 pictures=7 his=0 placed_by_map=36
2026-12-02 12:03:25 UTC  CROP  P01 P01_c01.jpg scan_box=1343,56,1457,106 size=700x307
2026-12-02 12:03:25 UTC  CROP  P04 P04_c01.jpg scan_box=672,606,952,662 size=700x140
2026-12-02 12:03:25 UTC  CROP  P05 P05_c01.jpg scan_box=1395,536,1648,681 size=700x401
2026-12-02 12:03:25 UTC  CROP  P05 P05_c02.jpg scan_box=281,675,503,747 size=700x227
2026-12-02 12:03:26 UTC  CROP  P07 P07_c01.jpg scan_box=1365,680,1502,773 size=700x475
2026-12-02 12:03:26 UTC  CROP  P08 P08_c01.jpg scan_box=625,737,778,804 size=700x307
2026-12-02 12:03:26 UTC  CROP  P09 P09_c01.jpg scan_box=1163,743,1325,837 size=700x406
2026-12-02 12:03:26 UTC  CROP  P10 P10_c01.jpg scan_box=709,870,1005,946 size=700x180
2026-12-02 12:03:27 UTC  CROP  P13 P13_c01.jpg scan_box=298,1112,560,1189 size=700x206
2026-12-02 12:03:27 UTC  CROP  P14 P14_c01.jpg scan_box=1409,1112,1551,1197 size=700x419
2026-12-02 12:03:27 UTC  CROP  P17 P17_c01.jpg scan_box=1429,1166,1609,1251 size=700x331
2026-12-02 12:03:27 UTC  CROP  P19 P19_c01.jpg scan_box=789,1282,956,1345 size=700x264
2026-12-02 12:03:27 UTC  CROP  P20 P20_c01.jpg scan_box=1117,1270,1414,1338 size=700x160
2026-12-02 12:03:28 UTC  CROP  P21 P21_c01.jpg scan_box=1117,1359,1328,1425 size=700x219
2026-12-02 12:03:28 UTC  CROP  P22 P22_c01.jpg scan_box=293,1456,560,1513 size=700x149
2026-12-02 12:03:28 UTC  CROP  P24 P24_c01.jpg scan_box=1068,1609,1162,1686 size=700x573
2026-12-02 12:03:28 UTC  CROP  P25 P25_c01.jpg scan_box=943,1712,1104,1772 size=700x261
2026-12-02 12:03:29 UTC  CROP  P27 P27_c01.jpg scan_box=507,1790,1008,1871 size=700x113
2026-12-02 12:03:29 UTC  CROP  P35 P35_c01.jpg scan_box=998,2285,1301,2344 size=700x136
2026-12-02 12:03:29 UTC  CROP  P36 P36_c01.jpg scan_box=1469,2293,1655,2345 size=700x196
2026-12-02 12:04:27 UTC  READINGS  places=24 letters=47 seen_sha256=353b72be17a416bedb001169baaa00363d147d48f2a164000698ce9f63e628e6
2026-12-02 12:05:43 UTC  CROP  X01 X01_c01.jpg scan_box=1131,867,1241,941 size=700x471 on=G03
2026-12-02 12:05:44 UTC  CROP  P12 P12_c01.jpg scan_box=523,993,708,1077 size=700x318
2026-12-02 12:07:18 UTC  APPLY  places=24 changed=10 page_sha256=bf929cee9fad4e244dd75bc685c8c4e8e935c7516fd6a2d332f07c805adbf938 answers_sha256=2a2dc0d55a5e3ef01576d4fb68116c5c8776bf48fd24777968ef63a0e2baa247 unknown_commands=0
2026-12-02 12:07:18 UTC  DONE  all conditions hold
2026-12-02 12:18:08 UTC  DONE  all conditions hold
```
