# How the run worked: Q41_01_41_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_01_41_004

Page: cote 41, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 13 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 8 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 33 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 18 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:18:39 UTC  PLACES  places=39 pictures=6 his=0 placed_by_map=48
2026-12-02 08:19:53 UTC  CROP  P01 P01_c01.jpg scan_box=1158,85,1354,157 size=700x257
2026-12-02 08:19:53 UTC  CROP  P02 P02_c01.jpg scan_box=1142,171,1375,226 size=700x165
2026-12-02 08:19:53 UTC  CROP  P03 P03_c01.jpg scan_box=387,182,793,238 size=700x97
2026-12-02 08:19:54 UTC  CROP  P03 P03_c02.jpg scan_box=791,179,1262,239 size=700x89
2026-12-02 08:19:54 UTC  CROP  P04 P04_c01.jpg scan_box=1272,209,1638,261 size=700x99
2026-12-02 08:19:55 UTC  CROP  P05 P05_c01.jpg scan_box=999,247,1246,291 size=700x125
2026-12-02 08:19:55 UTC  CROP  P06 P06_c01.jpg scan_box=779,269,1044,331 size=700x164
2026-12-02 08:19:56 UTC  CROP  P07 P07_c01.jpg scan_box=1153,289,1662,355 size=700x91
2026-12-02 08:19:56 UTC  CROP  P08 P08_c01.jpg scan_box=1528,329,1668,383 size=700x270
2026-12-02 08:19:57 UTC  CROP  P10 P10_c01.jpg scan_box=1326,368,1587,453 size=700x228
2026-12-02 08:19:57 UTC  CROP  P11 P11_c01.jpg scan_box=539,464,837,527 size=700x148
2026-12-02 08:19:57 UTC  CROP  P12 P12_c01.jpg scan_box=830,470,912,521 size=700x435
2026-12-02 08:19:58 UTC  CROP  P13 P13_c01.jpg scan_box=916,462,1141,522 size=700x187
2026-12-02 08:19:58 UTC  CROP  P14 P14_c01.jpg scan_box=1271,462,1637,523 size=700x117
2026-12-02 08:19:59 UTC  CROP  P16 P16_c01.jpg scan_box=1338,542,1593,606 size=700x176
2026-12-02 08:19:59 UTC  CROP  P18 P18_c01.jpg scan_box=1027,617,1173,680 size=700x302
2026-12-02 08:19:59 UTC  CROP  P19 P19_c01.jpg scan_box=331,662,832,759 size=700x136
2026-12-02 08:20:00 UTC  CROP  P20 P20_c01.jpg scan_box=365,730,552,797 size=700x251
2026-12-02 08:20:00 UTC  CROP  P21 P21_c01.jpg scan_box=671,735,915,793 size=700x166
2026-12-02 08:20:01 UTC  CROP  P23 P23_c01.jpg scan_box=299,791,558,867 size=700x205
2026-12-02 08:20:38 UTC  CROP  P22 P22_c01.jpg scan_box=183,781,275,857 size=700x578
2026-12-02 08:20:39 UTC  CROP  P27 P27_c01.jpg scan_box=1498,897,1664,965 size=700x287
2026-12-02 08:20:40 UTC  CROP  P29 P29_c01.jpg scan_box=360,1092,549,1161 size=700x256
2026-12-02 08:20:40 UTC  CROP  P34 P34_c01.jpg scan_box=674,1280,908,1361 size=700x242
2026-12-02 08:20:41 UTC  CROP  P36 P36_c01.jpg scan_box=356,1471,782,1549 size=700x128
2026-12-02 08:20:41 UTC  CROP  P37 P37_c01.jpg scan_box=811,1467,1172,1563 size=700x186
2026-12-02 08:20:42 UTC  CROP  P43 P43_c01.jpg scan_box=989,1762,1377,1833 size=700x128
2026-12-02 08:20:43 UTC  CROP  P44 P44_c01.jpg scan_box=1045,1847,1174,1912 size=700x353
2026-12-02 08:20:43 UTC  CROP  P45 P45_c01.jpg scan_box=380,1938,863,2007 size=700x100
2026-12-02 08:20:44 UTC  CROP  P46 P46_c01.jpg scan_box=1427,1915,1598,1995 size=700x327
2026-12-02 08:20:44 UTC  CROP  P49 P49_c01.jpg scan_box=0,412,332,721 size=700x652
2026-12-02 08:20:45 UTC  CROP  P50 P50_c01.jpg scan_box=11,408,302,675 size=700x642 on=page.jpg
2026-12-02 08:20:45 UTC  CROP  P52 P52_c01.jpg scan_box=24,1634,346,2090 size=494x700
2026-12-02 08:21:19 UTC  CROP  P03 P03_c03.jpg scan_box=723,188,877,222 size=700x155
2026-12-02 08:21:19 UTC  CROP  P04 P04_c02.jpg scan_box=662,212,819,245 size=700x147
2026-12-02 08:21:20 UTC  CROP  P15 P15_c01.jpg scan_box=535,543,614,602 size=700x523
2026-12-02 08:21:20 UTC  CROP  P49 P49_c02.jpg scan_box=0,545,275,721 size=700x448
2026-12-02 08:22:35 UTC  READINGS  places=39 letters=77 seen_sha256=24f9fc8f0c1a531b47e318c39d67d409c30697bab42a3a6cd77fdb7cad30d08e
2026-12-02 08:24:28 UTC  CROP  P04 P04_c03.jpg scan_box=521,212,813,245 size=700x79
2026-12-02 08:24:28 UTC  CROP  P35 P35_c01.jpg scan_box=443,1382,822,1467 size=700x157
2026-12-02 08:24:28 UTC  CROP  P07 P07_c02.jpg scan_box=1284,292,1367,333 size=700x346
2026-12-02 08:24:29 UTC  CROP  P33 P33_c01.jpg scan_box=1489,1164,1664,1239 size=700x300
2026-12-02 08:27:36 UTC  APPLY  places=39 changed=17 page_sha256=a30b89155edd4d58decec8ea4014fc6f26139e77b3cb684a0cce7feff1c9d214 answers_sha256=605551579ea64a8f2f19917ead6d0f9133d25ef43b57e2f21182368bab8ea322 unknown_commands=0
2026-12-02 08:27:36 UTC  DONE  all conditions hold
2026-12-02 09:03:54 UTC  DONE  all conditions hold
```
