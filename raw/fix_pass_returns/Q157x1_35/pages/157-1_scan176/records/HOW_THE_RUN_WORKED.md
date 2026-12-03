# How the run worked: Q157x1_35_157-1_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_35_157-1_176

Page: cote 157-1, scan 176. Written by tools/done.py from out/progress.log, 2026-12-03 18:14:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:13 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=24
2026-12-03 18:11:10 UTC  CROP  P01 P01_c01.jpg scan_box=374,49,496,208 size=537x700
2026-12-03 18:11:10 UTC  CROP  P03 P03_c01.jpg scan_box=253,199,611,287 size=700x172
2026-12-03 18:11:11 UTC  CROP  P04 P04_c01.jpg scan_box=362,285,628,358 size=700x192
2026-12-03 18:11:11 UTC  CROP  P07 P07_c01.jpg scan_box=1132,520,1473,596 size=700x156
2026-12-03 18:11:11 UTC  CROP  P08 P08_c01.jpg scan_box=447,668,667,748 size=700x255
2026-12-03 18:11:11 UTC  CROP  P08 P08_c02.jpg scan_box=774,665,1000,728 size=700x195
2026-12-03 18:11:11 UTC  CROP  P09 P09_c01.jpg scan_box=300,777,435,852 size=700x389
2026-12-03 18:11:12 UTC  CROP  P10 P10_c01.jpg scan_box=599,1125,853,1210 size=700x234
2026-12-03 18:11:12 UTC  CROP  P13 P13_c01.jpg scan_box=818,1646,1048,1723 size=700x234
2026-12-03 18:11:12 UTC  CROP  P14 P14_c01.jpg scan_box=483,1738,820,1842 size=700x216
2026-12-03 18:11:12 UTC  CROP  P15 P15_c01.jpg scan_box=491,1848,959,1945 size=700x145
2026-12-03 18:11:12 UTC  CROP  P16 P16_c01.jpg scan_box=534,1944,1020,2049 size=700x151
2026-12-03 18:11:12 UTC  CROP  P16 P16_c02.jpg scan_box=1029,1924,1346,2026 size=700x225
2026-12-03 18:11:13 UTC  CROP  P22 P22_c01.jpg scan_box=652,2260,752,2340 size=700x560
2026-12-03 18:11:13 UTC  CROP  P23 P23_c01.jpg scan_box=906,2267,966,2339 size=583x700
2026-12-03 18:11:13 UTC  CROP  P24 P24_c01.jpg scan_box=1137,2248,1654,2345 size=700x131
2026-12-03 18:12:10 UTC  READINGS  places=14 letters=14 seen_sha256=8f6c5e3f23a036c2bd061ae26b757a72e0350b5c28dde84ec4e54944063ce538
2026-12-03 18:13:54 UTC  CROP  P24 P24_c02.jpg scan_box=1508,2245,1638,2311 size=700x355
2026-12-03 18:14:54 UTC  APPLY  places=14 changed=11 page_sha256=d5c7de51e84f3365bd5782ced9c37a81ce76f01263d65abfc060a2004c473be8 answers_sha256=804efdace6a1e858e92c1a42e603f4754338714cf02c547f123954e593ab7351 unknown_commands=0
2026-12-03 18:14:54 UTC  DONE  all conditions hold
```
