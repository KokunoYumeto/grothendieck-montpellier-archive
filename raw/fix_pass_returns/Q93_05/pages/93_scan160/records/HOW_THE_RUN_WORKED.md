# How the run worked: Q93_05_93_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_05_93_160

Page: cote 93, scan 160. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:38 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=20
2026-12-02 11:43:34 UTC  CROP  P01 P01_c01.jpg scan_box=312,188,364,249 size=597x700
2026-12-02 11:43:34 UTC  CROP  P02 P02_c01.jpg scan_box=745,181,876,266 size=700x454
2026-12-02 11:43:35 UTC  CROP  P03 P03_c01.jpg scan_box=1425,203,1578,260 size=700x261
2026-12-02 11:43:35 UTC  CROP  P05 P05_c01.jpg scan_box=1320,280,1388,349 size=690x700
2026-12-02 11:43:35 UTC  CROP  P06 P06_c01.jpg scan_box=742,578,919,640 size=700x245
2026-12-02 11:43:35 UTC  CROP  P07 P07_c01.jpg scan_box=576,684,786,762 size=700x260
2026-12-02 11:43:35 UTC  CROP  P08 P08_c01.jpg scan_box=1352,638,1565,715 size=700x253
2026-12-02 11:43:36 UTC  CROP  P09 P09_c01.jpg scan_box=520,891,643,958 size=700x381
2026-12-02 11:43:36 UTC  CROP  P10 P10_c01.jpg scan_box=872,873,983,934 size=700x385
2026-12-02 11:43:36 UTC  CROP  P11 P11_c01.jpg scan_box=1271,853,1339,919 size=700x679
2026-12-02 11:43:36 UTC  CROP  P13 P13_c01.jpg scan_box=1171,1062,1382,1151 size=700x295
2026-12-02 11:43:36 UTC  CROP  P15 P15_c01.jpg scan_box=1019,1142,1475,1216 size=700x114
2026-12-02 11:43:37 UTC  CROP  P16 P16_c01.jpg scan_box=338,1320,424,1384 size=700x521
2026-12-02 11:43:37 UTC  CROP  P17 P17_c01.jpg scan_box=1276,1245,1451,1304 size=700x236
2026-12-02 11:43:37 UTC  CROP  P18 P18_c01.jpg scan_box=566,1315,916,1411 size=700x192
2026-12-02 11:43:37 UTC  CROP  P19 P19_c01.jpg scan_box=1057,1297,1324,1379 size=700x215
2026-12-02 11:43:37 UTC  CROP  P20 P20_c01.jpg scan_box=1015,1389,1420,1479 size=700x156
2026-12-02 11:45:02 UTC  CROP  P19 P19_c02.jpg scan_box=1222,1293,1320,1381 size=700x629
2026-12-02 11:45:02 UTC  CROP  P01 P01_c02.jpg scan_box=1478,741,1524,803 size=519x700 on=G03
2026-12-02 11:45:19 UTC  READINGS  places=17 letters=33 seen_sha256=3cddd245a3bf982b029e8f1c5ddee96ddcedf5d6226b3972d600b4bc58e54b04
2026-12-02 11:48:23 UTC  APPLY  places=17 changed=13 page_sha256=a8705671c996734a15706744efc069aa487280a2f100febc31ac5d95c13f34cf answers_sha256=6ec1a7ca9d94f28bf4f764e91662005f929c8fed0e12a01a2c6dc5f340748e41 unknown_commands=0
2026-12-02 11:48:23 UTC  DONE  all conditions hold
2026-12-02 12:15:42 UTC  DONE  all conditions hold
2026-12-02 12:20:56 UTC  DONE  all conditions hold
```
