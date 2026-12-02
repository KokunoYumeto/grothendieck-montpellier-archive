# How the run worked: Q31_02_31_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_02_31_061

Page: cote 31, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:27 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=22
2026-12-02 11:39:29 UTC  CROP  P01 P01_c01.jpg scan_box=429,127,716,205 size=700x190
2026-12-02 11:39:29 UTC  CROP  P04 P04_c01.jpg scan_box=1466,136,1607,227 size=700x452
2026-12-02 11:39:30 UTC  CROP  P05 P05_c01.jpg scan_box=1192,224,1354,295 size=700x307
2026-12-02 11:39:30 UTC  CROP  P06 P06_c01.jpg scan_box=1304,298,1493,385 size=700x322
2026-12-02 11:39:30 UTC  CROP  P07 P07_c01.jpg scan_box=874,388,1347,491 size=700x152
2026-12-02 11:39:31 UTC  CROP  P08 P08_c01.jpg scan_box=1040,487,1356,570 size=700x184
2026-12-02 11:39:31 UTC  CROP  P09 P09_c01.jpg scan_box=984,597,1313,703 size=700x226
2026-12-02 11:39:32 UTC  CROP  P10 P10_c01.jpg scan_box=1316,571,1568,670 size=700x275
2026-12-02 11:39:32 UTC  CROP  P11 P11_c01.jpg scan_box=1423,652,1658,711 size=700x176
2026-12-02 11:39:33 UTC  CROP  P13 P13_c01.jpg scan_box=729,733,1066,834 size=700x210
2026-12-02 11:39:33 UTC  CROP  P14 P14_c01.jpg scan_box=1208,726,1387,820 size=700x368
2026-12-02 11:39:34 UTC  CROP  P14 P14_c02.jpg scan_box=1399,733,1648,822 size=700x250
2026-12-02 11:39:34 UTC  CROP  P15 P15_c01.jpg scan_box=636,845,731,913 size=700x501
2026-12-02 11:39:35 UTC  CROP  P16 P16_c01.jpg scan_box=775,808,1098,939 size=700x284
2026-12-02 11:39:35 UTC  CROP  P16 P16_c02.jpg scan_box=782,941,1132,1074 size=700x266
2026-12-02 11:39:36 UTC  CROP  P17 P17_c01.jpg scan_box=1291,865,1642,962 size=700x193
2026-12-02 11:39:36 UTC  CROP  P18 P18_c01.jpg scan_box=1202,1210,1314,1483 size=287x700
2026-12-02 11:39:37 UTC  CROP  P19 P19_c01.jpg scan_box=424,1422,739,1532 size=700x244
2026-12-02 11:39:37 UTC  CROP  P20 P20_c01.jpg scan_box=143,1431,386,1668 size=700x683
2026-12-02 11:39:38 UTC  CROP  P21 P21_c01.jpg scan_box=202,1673,699,1788 size=700x162
2026-12-02 11:39:38 UTC  CROP  P22 P22_c01.jpg scan_box=191,1805,547,1922 size=700x230
2026-12-02 11:41:42 UTC  CROP  P21 P21_c02.jpg scan_box=812,1646,1265,1762 size=700x179
2026-12-02 11:41:42 UTC  CROP  P21 P21_c03.jpg scan_box=1253,1644,1584,1739 size=700x201
2026-12-02 11:41:43 UTC  CROP  P12 P12_c01.jpg scan_box=501,721,684,824 size=700x394 on=G03
2026-12-02 11:42:37 UTC  READINGS  places=22 letters=44 seen_sha256=b029dcecccc6b3b8cf3c939580b593f39ff3819db93efa3c742e486fa934df87
2026-12-02 11:44:39 UTC  APPLY  places=22 changed=6 page_sha256=1688d533d52b7e0c1c494c5e73d0ba24ed5edc491f8d177624218e901af1a299 answers_sha256=dbd9447dd1ee96b2413b7ad990b28deee35da94dae03646a14a8411eda83092a unknown_commands=0
2026-12-02 11:44:40 UTC  DONE  all conditions hold
2026-12-02 12:05:30 UTC  DONE  all conditions hold
```
