# How the run worked: Q157x2_80_157-2_402

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_80_157-2_402

Page: cote 157-2, scan 402. Written by tools/done.py from out/progress.log, 2026-12-03 17:40:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:23:01 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-03 17:24:21 UTC  CROP  P02 P02_c01.jpg scan_box=1390,236,1526,323 size=700x448
2026-12-03 17:24:21 UTC  CROP  P04 P04_c01.jpg scan_box=1299,326,1604,417 size=700x209
2026-12-03 17:24:22 UTC  CROP  P07 P07_c01.jpg scan_box=1224,492,1389,591 size=700x420
2026-12-03 17:24:22 UTC  CROP  P08 P08_c01.jpg scan_box=261,648,760,759 size=700x156
2026-12-03 17:24:23 UTC  CROP  P09 P09_c01.jpg scan_box=812,584,960,708 size=700x586
2026-12-03 17:24:23 UTC  CROP  P10 P10_c01.jpg scan_box=941,1051,1192,1132 size=700x226
2026-12-03 17:24:24 UTC  CROP  P10 P10_c02.jpg scan_box=1077,1129,1332,1240 size=700x305
2026-12-03 17:24:24 UTC  CROP  P11 P11_c01.jpg scan_box=278,1416,717,1517 size=700x161
2026-12-03 17:24:24 UTC  CROP  P12 P12_c01.jpg scan_box=606,1579,768,1671 size=700x398
2026-12-03 17:24:25 UTC  CROP  P17 P17_c01.jpg scan_box=920,2124,1198,2206 size=700x206
2026-12-03 17:24:25 UTC  CROP  P17 P17_c02.jpg scan_box=920,2207,1196,2289 size=700x208
2026-12-03 17:24:26 UTC  CROP  P18 P18_c01.jpg scan_box=11,1598,554,2276 size=561x700 on=page
2026-12-03 17:26:48 UTC  READINGS  places=10 letters=10 seen_sha256=7790ee2194f6f10a74808e87d173c8aa7196339f46d69cf428e71932264be68b
2026-12-03 17:28:54 UTC  CROP  P17 P17_c03.jpg scan_box=789,2144,931,2291 size=676x700 on=G04
2026-12-03 17:28:55 UTC  CROP  P18 P18_c02.jpg scan_box=77,2112,186,2212 size=700x642 on=G04
2026-12-03 17:28:56 UTC  CROP  X01 X01_c01.jpg scan_box=854,338,1116,435 size=700x259 on=G01
2026-12-03 17:28:56 UTC  CROP  X02 X02_c01.jpg scan_box=1172,1929,1301,2008 size=700x429 on=G04
2026-12-03 17:28:57 UTC  CROP  P06 P06_c01.jpg scan_box=934,536,1054,610 size=700x432 on=G01
2026-12-03 17:32:32 UTC  APPLY  places=10 changed=10 page_sha256=b32aedec8f2a3d55c7f05b96e762eda1cd286362855235fd375fa7eb5a9d79e7 answers_sha256=756ee983e5f9b8e0c255a9ef70c5a67060214c8c348444c6e4eb271e9b2c4055 unknown_commands=0
2026-12-03 17:32:32 UTC  DONE  all conditions hold
2026-12-03 17:40:50 UTC  DONE  all conditions hold
```
