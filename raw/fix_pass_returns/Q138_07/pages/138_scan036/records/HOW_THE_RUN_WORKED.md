# How the run worked: Q138_07_138_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_07_138_036

Page: cote 138, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 12:43:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:03:24 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=27
2026-12-02 12:05:03 UTC  CROP  P01 P01_c01.jpg scan_box=546,197,612,271 size=624x700
2026-12-02 12:05:04 UTC  CROP  P01 P01_c02.jpg scan_box=1043,197,1280,347 size=700x443
2026-12-02 12:05:05 UTC  CROP  P02 P02_c01.jpg scan_box=670,418,844,528 size=700x443 on=G02
2026-12-02 12:05:05 UTC  CROP  P02 P02_c02.jpg scan_box=1123,425,1293,628 size=586x700 on=G02
2026-12-02 12:05:05 UTC  CROP  P03 P03_c01.jpg scan_box=394,550,748,620 size=700x138
2026-12-02 12:05:06 UTC  CROP  P08 P08_c01.jpg scan_box=550,820,867,910 size=700x199
2026-12-02 12:05:06 UTC  CROP  P09 P09_c01.jpg scan_box=768,945,1029,1050 size=700x282
2026-12-02 12:05:06 UTC  CROP  P10 P10_c01.jpg scan_box=616,1052,1019,1215 size=700x283
2026-12-02 12:05:06 UTC  CROP  P12 P12_c01.jpg scan_box=1188,1230,1555,1309 size=700x151 on=G04
2026-12-02 12:05:07 UTC  CROP  P13 P13_c01.jpg scan_box=295,1328,451,1413 size=700x381 on=G04
2026-12-02 12:05:07 UTC  CROP  P15 P15_c01.jpg scan_box=706,1316,916,1417 size=700x337 on=G04
2026-12-02 12:05:07 UTC  CROP  P17 P17_c01.jpg scan_box=1376,1313,1632,1428 size=700x314
2026-12-02 12:05:07 UTC  CROP  P18 P18_c01.jpg scan_box=442,1442,626,1538 size=700x365 on=G04
2026-12-02 12:05:07 UTC  CROP  P19 P19_c01.jpg scan_box=1015,1434,1267,1527 size=700x258
2026-12-02 12:05:08 UTC  CROP  P21 P21_c01.jpg scan_box=721,1596,1182,1757 size=700x244
2026-12-02 12:05:08 UTC  CROP  P22 P22_c01.jpg scan_box=950,1995,1072,2110 size=700x660
2026-12-02 12:05:08 UTC  CROP  P23 P23_c01.jpg scan_box=300,2151,559,2235 size=700x227
2026-12-02 12:05:08 UTC  CROP  P25 P25_c01.jpg scan_box=1348,2207,1514,2289 size=700x346
2026-12-02 12:05:09 UTC  CROP  P26 P26_c01.jpg scan_box=716,2272,838,2346 size=700x425
2026-12-02 12:05:09 UTC  CROP  P27 P27_c01.jpg scan_box=1194,2273,1412,2344 size=700x228
2026-12-02 12:05:09 UTC  CROP  P28 P28_c01.jpg scan_box=31,1190,438,1430 size=700x413
2026-12-02 12:05:09 UTC  CROP  P31 P31_c01.jpg scan_box=149,1250,351,1410 size=700x554 on=G04
2026-12-02 12:06:36 UTC  CROP  P03 P03_c02.jpg scan_box=283,674,734,829 size=700x241
2026-12-02 12:06:36 UTC  CROP  P29 P29_c01.jpg scan_box=15,2095,227,2350 size=582x700
2026-12-02 12:07:54 UTC  READINGS  places=21 letters=41 seen_sha256=1bafda9460eac66a062a367358ae84234940e99dad473095ab406c1d17bc6c91
2026-12-02 12:09:21 UTC  CROP  P02 P02_c03.jpg scan_box=1240,468,1387,515 size=700x224 on=G02
2026-12-02 12:09:21 UTC  CROP  P12 P12_c02.jpg scan_box=1385,1236,1533,1301 size=700x307 on=G04
2026-12-02 12:12:05 UTC  APPLY  places=21 changed=11 page_sha256=e440438b0208b849be41027e89f0df315b77f9e7bb807081df437d9d524cad73 answers_sha256=8e9d85323f70f2324355a5813680a75bb9d663fe85acbe65e23020d42118ccb6 unknown_commands=0
2026-12-02 12:12:05 UTC  DONE  all conditions hold
2026-12-02 12:43:32 UTC  DONE  all conditions hold
```
