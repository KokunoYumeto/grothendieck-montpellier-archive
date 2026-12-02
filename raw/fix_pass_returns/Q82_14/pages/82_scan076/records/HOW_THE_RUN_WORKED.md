# How the run worked: Q82_14_82_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_14_82_076

Page: cote 82, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:05:17 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=15
2026-12-02 13:06:37 UTC  CROP  P01 P01_c01.jpg scan_box=281,72,438,214 size=700x633
2026-12-02 13:06:38 UTC  CROP  P03 P03_c01.jpg scan_box=587,332,679,438 size=608x700
2026-12-02 13:06:38 UTC  CROP  P04 P04_c01.jpg scan_box=775,420,896,548 size=662x700
2026-12-02 13:06:38 UTC  CROP  P05 P05_c01.jpg scan_box=629,539,737,717 size=425x700
2026-12-02 13:06:38 UTC  CROP  P05 P05_c02.jpg scan_box=891,549,1022,760 size=435x700
2026-12-02 13:06:39 UTC  CROP  P06 P06_c01.jpg scan_box=634,822,807,913 size=700x368
2026-12-02 13:06:39 UTC  CROP  P08 P08_c01.jpg scan_box=749,1126,1070,1193 size=700x146
2026-12-02 13:06:39 UTC  CROP  P10 P10_c01.jpg scan_box=1414,1183,1573,1290 size=700x471
2026-12-02 13:06:39 UTC  CROP  P11 P11_c01.jpg scan_box=723,1403,817,1549 size=451x700
2026-12-02 13:06:40 UTC  CROP  P13 P13_c01.jpg scan_box=856,1544,1119,1648 size=700x277
2026-12-02 13:06:40 UTC  CROP  P13 P13_c02.jpg scan_box=1131,1537,1317,1644 size=700x403
2026-12-02 13:06:40 UTC  CROP  P14 P14_c01.jpg scan_box=341,1917,528,2023 size=700x397
2026-12-02 13:06:40 UTC  CROP  P15 P15_c01.jpg scan_box=772,2014,982,2159 size=700x483
2026-12-02 13:06:40 UTC  CROP  P15 P15_c02.jpg scan_box=793,2134,1002,2285 size=700x506
2026-12-02 13:06:41 UTC  CROP  P16 P16_c01.jpg scan_box=41,2159,467,2295 size=700x223 on=G05
2026-12-02 13:08:14 UTC  READINGS  places=13 letters=24 seen_sha256=8a14fe30f87d8bdd2cf482f85b855d261cecde5484eb015b617585c438f4a075
2026-12-02 13:09:26 UTC  CROP  P15 P15_c03.jpg scan_box=962,2033,1085,2131 size=700x558
2026-12-02 13:09:26 UTC  CROP  P02 P02_c01.jpg scan_box=676,117,961,207 size=700x221
2026-12-02 13:13:31 UTC  APPLY  places=13 changed=3 page_sha256=f7f8504e5c577ac35a501c97224d025a67a5da2fbd340e570ae6fbf348d6e4ef answers_sha256=17f9792b3f384b4fbb49faf5c0d9b6b28ff0ccef7f13b2876a5beff408bbfb47 unknown_commands=0
2026-12-02 13:13:32 UTC  DONE  all conditions hold
2026-12-02 13:18:54 UTC  DONE  all conditions hold
```
