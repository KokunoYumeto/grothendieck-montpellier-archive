# How the run worked: Q83_05_83_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_05_83_178

Page: cote 83, scan 178. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:12:32 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=20
2026-12-02 12:14:06 UTC  CROP  P01 P01_c01.jpg scan_box=325,198,634,323 size=700x283
2026-12-02 12:14:06 UTC  CROP  P02 P02_c01.jpg scan_box=796,301,1392,432 size=700x154
2026-12-02 12:14:07 UTC  CROP  P05 P05_c01.jpg scan_box=215,775,514,913 size=700x323
2026-12-02 12:14:07 UTC  CROP  P06 P06_c01.jpg scan_box=527,765,701,895 size=700x523
2026-12-02 12:14:07 UTC  CROP  P07 P07_c01.jpg scan_box=600,925,778,1044 size=700x468
2026-12-02 12:14:07 UTC  CROP  P09 P09_c01.jpg scan_box=492,1257,989,1367 size=700x155
2026-12-02 12:14:08 UTC  CROP  P11 P11_c01.jpg scan_box=680,1395,865,1466 size=700x269
2026-12-02 12:14:08 UTC  CROP  P15 P15_c01.jpg scan_box=1118,1759,1660,1875 size=700x150
2026-12-02 12:14:08 UTC  CROP  P15 P15_c02.jpg scan_box=1240,1852,1662,2013 size=700x267
2026-12-02 12:14:08 UTC  CROP  P16 P16_c01.jpg scan_box=437,1966,671,2064 size=700x293
2026-12-02 12:14:09 UTC  CROP  P17 P17_c01.jpg scan_box=291,2125,535,2170 size=700x129
2026-12-02 12:14:09 UTC  CROP  P19 P19_c01.jpg scan_box=301,2250,587,2336 size=700x210
2026-12-02 12:14:09 UTC  CROP  P20 P20_c01.jpg scan_box=1189,2219,1656,2284 size=700x97
2026-12-02 12:14:09 UTC  CROP  P21 P21_c01.jpg scan_box=24,1793,355,2045 size=700x533
2026-12-02 12:14:09 UTC  CROP  P21 P21_c02.jpg scan_box=19,2025,442,2276 size=700x415
2026-12-02 12:15:56 UTC  READINGS  places=15 letters=30 seen_sha256=0c0226ddf7c49ed5d6fad3b08f8f93e348bc0f9adf7cdcbc13c8656ae3e68451
2026-12-02 12:18:06 UTC  CROP  P16 P16_c02.jpg scan_box=414,2017,673,2122 size=700x284 on=G05
2026-12-02 12:18:06 UTC  CROP  P21 P21_c03.jpg scan_box=185,2043,479,2248 size=700x488
2026-12-02 12:20:11 UTC  APPLY  places=15 changed=8 page_sha256=e15560e5899c8511288877dfbdb335bd391efbfe1b6e435fad5e3389a1e8a7c9 answers_sha256=44c496da84fc7aa579f0f4f09b0809f787ad78f33ba1a96795af730bbaabc5d1 unknown_commands=0
2026-12-02 12:20:11 UTC  DONE  all conditions hold
2026-12-02 12:57:12 UTC  DONE  all conditions hold
```
