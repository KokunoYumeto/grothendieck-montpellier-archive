# How the run worked: Q7_50_7_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_50_7_048

Page: cote 7, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 11:59:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:28:21 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=18
2026-12-02 11:29:32 UTC  CROP  P01 P01_c01.jpg scan_box=433,124,605,206 size=700x334
2026-12-02 11:29:33 UTC  CROP  P04 P04_c01.jpg scan_box=687,215,889,281 size=700x229
2026-12-02 11:29:33 UTC  CROP  P07 P07_c01.jpg scan_box=792,466,1023,537 size=700x215
2026-12-02 11:29:33 UTC  CROP  P08 P08_c01.jpg scan_box=900,520,1090,656 size=700x501
2026-12-02 11:29:33 UTC  CROP  P10 P10_c01.jpg scan_box=576,1092,891,1229 size=700x304
2026-12-02 11:29:33 UTC  CROP  P10 P10_c02.jpg scan_box=894,1096,1244,1227 size=700x262
2026-12-02 11:29:34 UTC  CROP  P11 P11_c01.jpg scan_box=814,1231,920,1301 size=700x462
2026-12-02 11:29:34 UTC  CROP  P13 P13_c01.jpg scan_box=1093,1305,1251,1426 size=700x536
2026-12-02 11:29:34 UTC  CROP  P14 P14_c01.jpg scan_box=647,1446,770,1595 size=578x700
2026-12-02 11:29:34 UTC  CROP  P14 P14_c02.jpg scan_box=813,1443,1091,1564 size=700x305
2026-12-02 11:29:35 UTC  CROP  P15 P15_c01.jpg scan_box=513,1638,682,1772 size=700x555
2026-12-02 11:29:35 UTC  CROP  P15 P15_c02.jpg scan_box=685,1624,963,1772 size=700x373
2026-12-02 11:29:35 UTC  CROP  P15 P15_c03.jpg scan_box=986,1626,1392,1834 size=700x359
2026-12-02 11:29:35 UTC  CROP  P17 P17_c01.jpg scan_box=557,1917,1439,2004 size=700x69
2026-12-02 11:29:36 UTC  CROP  P18 P18_c01.jpg scan_box=555,2013,726,2125 size=700x458
2026-12-02 11:29:36 UTC  CROP  P18 P18_c02.jpg scan_box=729,2009,966,2126 size=700x346
2026-12-02 11:29:36 UTC  CROP  P18 P18_c03.jpg scan_box=975,2004,1314,2115 size=700x229
2026-12-02 11:29:36 UTC  CROP  P19 P19_c01.jpg scan_box=34,404,557,797 size=700x526 on=page.jpg
2026-12-02 11:29:37 UTC  CROP  P20 P20_c01.jpg scan_box=346,274,831,618 size=700x496 on=page.jpg
2026-12-02 11:31:21 UTC  READINGS  places=15 letters=28 seen_sha256=8755a7e23c1e531f044c74c2806be5a846116afb5feefff17c8b7c7a82810e7b
2026-12-02 11:33:11 UTC  CROP  X01 X01_c01.jpg scan_box=799,473,878,532 size=700x523 on=G01
2026-12-02 11:33:12 UTC  CROP-REFUSED  P20 used=20 cap=19
2026-12-02 11:34:30 UTC  APPLY  places=15 changed=7 page_sha256=e22ef9a695493dfe553c9cfe28406f0010a77e0a311979e802e6f83ede5e180b answers_sha256=54e58a37a7d5f9888794290a2f948ce2b471d56e4d3eca565ca4e2c01f609990 unknown_commands=0
2026-12-02 11:34:30 UTC  DONE  all conditions hold
2026-12-02 11:59:04 UTC  DONE  all conditions hold
```
