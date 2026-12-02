# How the run worked: P70_04_70_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_04_70_076

Page: cote 70, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 08:38:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:03:58 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-02 08:05:37 UTC  CROP  P01 P01_c01.jpg scan_box=151,310,449,390 size=700x188
2026-12-02 08:05:37 UTC  CROP  P01 P01_c02.jpg scan_box=147,391,441,473 size=700x195
2026-12-02 08:05:37 UTC  CROP  P01 P01_c03.jpg scan_box=755,188,871,245 size=700x344
2026-12-02 08:05:37 UTC  CROP  P01 P01_c04.jpg scan_box=517,317,1007,397 size=700x114
2026-12-02 08:05:38 UTC  CROP  P01 P01_c05.jpg scan_box=513,401,1010,481 size=700x113
2026-12-02 08:05:38 UTC  CROP  P02 P02_c01.jpg scan_box=411,530,637,586 size=700x173
2026-12-02 08:05:38 UTC  CROP  P02 P02_c02.jpg scan_box=635,609,946,693 size=700x189
2026-12-02 08:05:38 UTC  CROP  P02 P02_c03.jpg scan_box=925,612,1256,691 size=700x167
2026-12-02 08:05:38 UTC  CROP  P02 P02_c04.jpg scan_box=1232,606,1530,687 size=700x190
2026-12-02 08:05:38 UTC  CROP  P04 P04_c01.jpg scan_box=1035,742,1405,856 size=700x216
2026-12-02 08:05:39 UTC  CROP  P05 P05_c01.jpg scan_box=616,994,936,1068 size=700x162
2026-12-02 08:05:39 UTC  CROP  P06 P06_c01.jpg scan_box=1219,1083,1443,1177 size=700x294
2026-12-02 08:05:39 UTC  CROP  P07 P07_c01.jpg scan_box=629,1226,831,1301 size=700x260
2026-12-02 08:05:39 UTC  CROP  P08 P08_c01.jpg scan_box=29,1203,236,1430 size=638x700
2026-12-02 08:05:39 UTC  CROP  P09 P09_c01.jpg scan_box=280,1366,619,1489 size=700x254
2026-12-02 08:05:39 UTC  CROP  P09 P09_c02.jpg scan_box=864,1375,1211,1477 size=700x206
2026-12-02 08:05:39 UTC  CROP  P11 P11_c01.jpg scan_box=1066,1478,1642,1552 size=700x90
2026-12-02 08:05:40 UTC  CROP  P13 P13_c01.jpg scan_box=283,1647,514,1741 size=700x285
2026-12-02 08:05:40 UTC  CROP  P13 P13_c02.jpg scan_box=782,1632,1269,1749 size=700x168
2026-12-02 08:05:40 UTC  CROP  P15 P15_c01.jpg scan_box=960,1830,1396,1893 size=700x101
2026-12-02 08:05:40 UTC  CROP  P16 P16_c01.jpg scan_box=303,1891,465,1944 size=700x229
2026-12-02 08:07:10 UTC  READINGS  places=14 letters=26 seen_sha256=7da2f1d8cf6ab00ce6eb9fa783b66dd014861354c44d39497f08cbf6c578d032
2026-12-02 08:12:28 UTC  APPLY  places=14 changed=11 page_sha256=fa716de23138e069bd8a4a0be6a9ecd33dac03e3440cf51aff644fadcdf21141 answers_sha256=56f50e8aecc0b93c98021bd6f0c20499038532a10b71a4d5a70019acc22c0370 unknown_commands=0
2026-12-02 08:12:28 UTC  DONE-NOT-YET  2 missing
2026-12-02 08:14:05 UTC  CROP  P10 P10_c01.jpg scan_box=641,1491,868,1559 size=700x210
2026-12-02 08:14:05 UTC  CROP  P18 P18_c01.jpg scan_box=1129,1891,1450,1955 size=700x140
2026-12-02 08:15:14 UTC  APPLY  places=14 changed=11 page_sha256=b8c264eea072da3e0321ec3777d6ea784c8732535f185adb9561ea27c22e8062 answers_sha256=a751e5d98afc4ed507315ba174790f0be2ea28556d8eb8da1863255e2995a8ec unknown_commands=0
2026-12-02 08:15:14 UTC  DONE  all conditions hold
2026-12-02 08:38:09 UTC  DONE  all conditions hold
2026-12-02 08:38:35 UTC  DONE  all conditions hold
```
