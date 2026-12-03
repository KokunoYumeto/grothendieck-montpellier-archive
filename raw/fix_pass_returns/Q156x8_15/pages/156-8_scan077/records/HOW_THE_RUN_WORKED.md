# How the run worked: Q156x8_15_156-8_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_15_156-8_077

Page: cote 156-8, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:14 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=13
2026-12-03 15:23:55 UTC  CROP  P01 P01_c01.jpg scan_box=1074,101,1448,192 size=700x170
2026-12-03 15:23:56 UTC  CROP  P02 P02_c01.jpg scan_box=1402,155,1666,339 size=700x488 on=page.jpg
2026-12-03 15:23:56 UTC  CROP  P03 P03_c01.jpg scan_box=641,364,1364,507 size=700x138
2026-12-03 15:23:57 UTC  CROP  P07 P07_c01.jpg scan_box=1155,1164,1474,1268 size=700x228 on=G02
2026-12-03 15:23:58 UTC  CROP  P08 P08_c01.jpg scan_box=278,1352,425,1437 size=700x405
2026-12-03 15:23:58 UTC  CROP  P09 P09_c01.jpg scan_box=504,1373,878,1529 size=700x292
2026-12-03 15:23:59 UTC  CROP  P11 P11_c01.jpg scan_box=823,1919,1192,2035 size=700x220
2026-12-03 15:24:00 UTC  CROP  P11 P11_c02.jpg scan_box=1288,1918,1542,2023 size=700x289
2026-12-03 15:24:01 UTC  CROP  P12 P12_c01.jpg scan_box=399,2129,628,2231 size=700x312
2026-12-03 15:24:02 UTC  CROP  P12 P12_c02.jpg scan_box=930,2145,1340,2289 size=700x246
2026-12-03 15:24:03 UTC  CROP  P13 P13_c01.jpg scan_box=266,2263,614,2335 size=700x145
2026-12-03 15:24:04 UTC  CROP  P14 P14_c01.jpg scan_box=16,756,304,1041 size=700x693 on=G02
2026-12-03 15:24:04 UTC  CROP  P14 P14_c02.jpg scan_box=127,572,452,847 size=700x592 on=G02
2026-12-03 15:25:56 UTC  READINGS  places=8 letters=15 seen_sha256=7533196ac6ce50345947c51c87fa81a8b60f7c78de6455c78651e7c9ea29d3e7
2026-12-03 15:28:17 UTC  APPLY  places=8 changed=6 page_sha256=fea5c2a73d2d20d6dcfc60218f8d91a1c1734b75029f344f6a929596efe5ff1f answers_sha256=4c5b9c0123283e8f6f0091caecf32fb8182626f77170296b95d19fb99939f807 unknown_commands=0
2026-12-03 15:28:17 UTC  DONE  all conditions hold
```
