# How the run worked: Q126_01_126_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_01_126_003

Page: cote 126, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 9 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:27:27 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=26
2026-12-02 09:28:19 UTC  CROP  P01 P01_c01.jpg scan_box=387,81,575,167 size=700x320
2026-12-02 09:28:19 UTC  CROP  P01 P01_c02.jpg scan_box=687,91,879,168 size=700x281
2026-12-02 09:28:19 UTC  CROP  P02 P02_c01.jpg scan_box=274,179,377,251 size=700x489
2026-12-02 09:28:19 UTC  CROP  P03 P03_c01.jpg scan_box=460,192,671,245 size=700x176
2026-12-02 09:28:20 UTC  CROP  P05 P05_c01.jpg scan_box=735,276,917,329 size=700x204
2026-12-02 09:28:20 UTC  CROP  P06 P06_c01.jpg scan_box=293,368,465,443 size=700x305
2026-12-02 09:28:20 UTC  CROP  P07 P07_c01.jpg scan_box=710,461,883,537 size=700x308
2026-12-02 09:28:20 UTC  CROP  P08 P08_c01.jpg scan_box=1332,444,1551,520 size=700x243
2026-12-02 09:28:20 UTC  CROP  P09 P09_c01.jpg scan_box=1043,522,1377,596 size=700x155
2026-12-02 09:28:21 UTC  CROP  P10 P10_c01.jpg scan_box=1443,509,1573,584 size=700x404
2026-12-02 09:28:21 UTC  CROP  P11 P11_c01.jpg scan_box=469,618,583,713 size=700x583
2026-12-02 09:28:21 UTC  CROP  P13 P13_c01.jpg scan_box=331,751,447,838 size=700x525
2026-12-02 09:28:21 UTC  CROP  P14 P14_c01.jpg scan_box=1318,816,1513,886 size=700x251
2026-12-02 09:28:21 UTC  CROP  P16 P16_c01.jpg scan_box=1166,917,1406,995 size=700x228
2026-12-02 09:28:21 UTC  CROP  P17 P17_c01.jpg scan_box=823,1022,925,1099 size=700x528
2026-12-02 09:28:22 UTC  CROP  P18 P18_c01.jpg scan_box=503,1236,755,1342 size=700x294
2026-12-02 09:28:22 UTC  CROP  P19 P19_c01.jpg scan_box=382,1365,731,1439 size=700x148
2026-12-02 09:28:22 UTC  CROP  P22 P22_c01.jpg scan_box=824,1582,1039,1683 size=700x329
2026-12-02 09:28:22 UTC  CROP  P23 P23_c01.jpg scan_box=600,1817,731,1907 size=700x481
2026-12-02 09:28:22 UTC  CROP  P23 P23_c02.jpg scan_box=1020,1801,1348,1898 size=700x207
2026-12-02 09:29:08 UTC  READINGS  places=18 letters=34 seen_sha256=91f9fdef0708ad687e0d1b955784cf2e7bc08e8e9106555ceaf9137dbddc7983
2026-12-02 09:30:47 UTC  APPLY  places=18 changed=9 page_sha256=0e93732da9585254abd540f943b70754d03a4a67b560329f666c0279a31e36fa answers_sha256=a73fee277c2d37a6d0a27a0a9802e7bdd4a1a61a74e75de9a9d895721709a134 unknown_commands=0
2026-12-02 09:30:47 UTC  DONE  all conditions hold
2026-12-02 09:50:19 UTC  DONE  all conditions hold
```
