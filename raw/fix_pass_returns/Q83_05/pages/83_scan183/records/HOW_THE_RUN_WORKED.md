# How the run worked: Q83_05_83_183

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_05_83_183

Page: cote 83, scan 183. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:26 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=15
2026-12-02 12:41:49 UTC  CROP  P01 P01_c01.jpg scan_box=151,47,279,159 size=700x612 on=page.jpg
2026-12-02 12:41:49 UTC  CROP  P02 P02_c01.jpg scan_box=1025,311,1271,403 size=700x262
2026-12-02 12:41:49 UTC  CROP  P03 P03_c01.jpg scan_box=1315,330,1536,381 size=700x162
2026-12-02 12:41:50 UTC  CROP  P04 P04_c01.jpg scan_box=1310,360,1572,416 size=700x150
2026-12-02 12:41:50 UTC  CROP  P05 P05_c01.jpg scan_box=510,712,841,808 size=700x203
2026-12-02 12:41:50 UTC  CROP  P05 P05_c02.jpg scan_box=1090,699,1390,860 size=700x376
2026-12-02 12:41:50 UTC  CROP  P08 P08_c01.jpg scan_box=219,1516,378,1594 size=700x343
2026-12-02 12:41:50 UTC  CROP  P09 P09_c01.jpg scan_box=1093,1496,1276,1575 size=700x302
2026-12-02 12:41:51 UTC  CROP  P10 P10_c01.jpg scan_box=1410,1475,1641,1607 size=700x400
2026-12-02 12:41:51 UTC  CROP  P12 P12_c01.jpg scan_box=316,1971,455,2042 size=700x358
2026-12-02 12:41:51 UTC  CROP  P13 P13_c01.jpg scan_box=734,2128,1017,2197 size=700x171
2026-12-02 12:41:51 UTC  CROP  P16 P16_c01.jpg scan_box=749,18,959,103 size=700x283 on=G01
2026-12-02 12:41:51 UTC  CROP  P16 P16_c02.jpg scan_box=1243,13,1512,111 size=700x255 on=G01
2026-12-02 12:41:52 UTC  CROP  P17 P17_c01.jpg scan_box=7,454,646,901 size=700x490 on=page.jpg
2026-12-02 12:41:52 UTC  CROP  P17 P17_c02.jpg scan_box=173,555,537,695 size=700x269 on=G03
2026-12-02 12:44:17 UTC  READINGS  places=12 letters=22 seen_sha256=e9e5ac1fdc6aa039cf53a4713e6b8c81cb17a6e6465ef65df5b78424d2e1a62d
2026-12-02 12:47:39 UTC  CROP  X01 X01_c01.jpg scan_box=572,2223,698,2338 size=700x639 on=G06
2026-12-02 12:51:23 UTC  APPLY  places=12 changed=8 page_sha256=2afedb73b278ee78b19370ec475fe99085fb0064209a5126d892ed002682ab34 answers_sha256=b51a7930e036bd4aaee70102647fef6a7c7260616bc2b9483a14d011756acac6 unknown_commands=1
2026-12-02 12:51:23 UTC  DONE  all conditions hold
2026-12-02 12:52:45 UTC  DONE  all conditions hold
2026-12-02 12:57:13 UTC  DONE  all conditions hold
```
