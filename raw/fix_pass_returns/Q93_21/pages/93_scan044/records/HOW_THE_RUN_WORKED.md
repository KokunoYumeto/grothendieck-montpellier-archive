# How the run worked: Q93_21_93_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_21_93_044

Page: cote 93, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:40:20 UTC  PLACES  places=9 pictures=8 his=0 placed_by_map=31
2026-12-02 13:41:38 UTC  CROP  P08 P08_c01.jpg scan_box=1587,509,1730,573 size=700x313
2026-12-02 13:41:38 UTC  CROP  P10 P10_c01.jpg scan_box=701,575,807,670 size=700x627
2026-12-02 13:41:38 UTC  CROP  P11 P11_c01.jpg scan_box=625,609,807,669 size=700x231
2026-12-02 13:41:38 UTC  CROP  P12 P12_c01.jpg scan_box=604,643,774,702 size=700x243
2026-12-02 13:41:38 UTC  CROP  P22 P22_c01.jpg scan_box=322,1316,480,1380 size=700x284
2026-12-02 13:41:38 UTC  CROP  P24 P24_c01.jpg scan_box=652,1514,832,1608 size=700x366
2026-12-02 13:41:39 UTC  CROP  P24 P24_c02.jpg scan_box=824,1511,980,1614 size=700x462
2026-12-02 13:41:39 UTC  CROP  P26 P26_c01.jpg scan_box=716,1884,903,1974 size=700x337
2026-12-02 13:41:39 UTC  CROP  P26 P26_c02.jpg scan_box=1121,1879,1372,1981 size=700x284
2026-12-02 13:41:39 UTC  CROP  P32 P32_c01.jpg scan_box=11,801,318,1234 size=496x700 on=page.jpg
2026-12-02 13:41:39 UTC  CROP  P33 P33_c01.jpg scan_box=11,974,318,1375 size=536x700 on=page.jpg
2026-12-02 13:44:53 UTC  READINGS  places=9 letters=17 seen_sha256=33e3451feab213eb01649d5676bccdd6e0b822c496bf5689dc6250749b036c0f
2026-12-02 13:47:06 UTC  CROP  X01 X01_c01.jpg scan_box=239,1748,487,1839 size=700x257 on=page.jpg
2026-12-02 13:49:50 UTC  APPLY  places=9 changed=8 page_sha256=cf1b79c03f8512480fb825dc970b002fb0474ec9539daf21ab7aa26020480f30 answers_sha256=4522b8f5155f92d66fa7e6cf6869493041d396e63167e757fe0ccde7eb2f7da5 unknown_commands=0
2026-12-02 13:49:50 UTC  DONE  all conditions hold
2026-12-02 14:19:21 UTC  DONE  all conditions hold
```
