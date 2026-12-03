# How the run worked: Q156x7_09_156-7_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_09_156-7_051

Page: cote 156-7, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 08:59:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:54:13 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=29
2026-12-03 08:55:36 UTC  CROP  P01 P01_c01.jpg scan_box=313,105,813,248 size=700x200
2026-12-03 08:55:36 UTC  CROP  P02 P02_c01.jpg scan_box=1034,272,1328,355 size=700x198
2026-12-03 08:55:36 UTC  CROP  P03 P03_c01.jpg scan_box=725,359,830,449 size=700x600
2026-12-03 08:55:36 UTC  CROP  P05 P05_c01.jpg scan_box=776,540,1280,641 size=700x140
2026-12-03 08:55:36 UTC  CROP  P06 P06_c01.jpg scan_box=1422,633,1526,717 size=700x565
2026-12-03 08:55:36 UTC  CROP  P07 P07_c01.jpg scan_box=919,747,996,820 size=700x664
2026-12-03 08:55:36 UTC  CROP  P08 P08_c01.jpg scan_box=1294,744,1647,829 size=700x169
2026-12-03 08:55:36 UTC  CROP  P09 P09_c01.jpg scan_box=1372,844,1643,928 size=700x217
2026-12-03 08:55:37 UTC  CROP  P10 P10_c01.jpg scan_box=1008,1140,1142,1206 size=700x345
2026-12-03 08:55:37 UTC  CROP  P11 P11_c01.jpg scan_box=1424,1122,1510,1202 size=700x651
2026-12-03 08:55:37 UTC  CROP  P13 P13_c01.jpg scan_box=280,1341,379,1430 size=700x629
2026-12-03 08:55:37 UTC  CROP  P14 P14_c01.jpg scan_box=1191,1338,1318,1439 size=700x557
2026-12-03 08:55:37 UTC  CROP  P18 P18_c01.jpg scan_box=1223,1379,1330,1472 size=700x608
2026-12-03 08:55:37 UTC  CROP  P18 P18_c02.jpg scan_box=1304,1372,1501,1453 size=700x288
2026-12-03 08:55:37 UTC  CROP  P21 P21_c01.jpg scan_box=293,1579,551,1667 size=700x239
2026-12-03 08:55:38 UTC  CROP  P22 P22_c01.jpg scan_box=1127,1571,1585,1668 size=700x148
2026-12-03 08:55:38 UTC  CROP  P24 P24_c01.jpg scan_box=1195,1736,1306,1804 size=700x429
2026-12-03 08:55:38 UTC  CROP  P25 P25_c01.jpg scan_box=280,1950,476,2014 size=700x229
2026-12-03 08:55:38 UTC  CROP  P27 P27_c01.jpg scan_box=673,2025,769,2080 size=700x401
2026-12-03 08:55:38 UTC  CROP  P28 P28_c01.jpg scan_box=1166,2003,1280,2079 size=700x467
2026-12-03 08:55:38 UTC  CROP  P29 P29_c01.jpg scan_box=1183,2160,1275,2238 size=700x593
2026-12-03 08:55:39 UTC  CROP  P29 P29_c02.jpg scan_box=1301,2178,1515,2254 size=700x249
2026-12-03 08:56:47 UTC  READINGS  places=27 letters=52 seen_sha256=493831c6ee18d5cc2daed3a2616d9edc26b0d6e4aa014fbfbfb88793a8471a3f
2026-12-03 08:58:06 UTC  CROP  P08 P08_c02.jpg scan_box=280,857,419,941 size=700x423
2026-12-03 08:58:06 UTC  CROP  X01 X01_c01.jpg scan_box=529,754,703,831 size=700x310 on=G02
2026-12-03 08:58:06 UTC  CROP  X02 X02_c01.jpg scan_box=1360,2078,1647,2180 size=700x249 on=G04
2026-12-03 08:59:21 UTC  APPLY  places=27 changed=14 page_sha256=c4acb4bf397b15321a1d05abd71685ead406b64db99ae7f4c55f7598a52ce4c8 answers_sha256=e0044cd1170871983d4fb344dc2d7811fb91e0ea08715eee827357f225cf6c49 unknown_commands=0
2026-12-03 08:59:21 UTC  DONE  all conditions hold
```
