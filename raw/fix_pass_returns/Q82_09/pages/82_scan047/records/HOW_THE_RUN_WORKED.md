# How the run worked: Q82_09_82_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_09_82_047

Page: cote 82, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 12:42:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:03:58 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=18
2026-12-02 12:05:52 UTC  CROP  P01 P01_c01.jpg scan_box=260,124,514,209 size=700x234
2026-12-02 12:05:52 UTC  CROP  P03 P03_c01.jpg scan_box=528,224,917,486 size=700x471
2026-12-02 12:05:53 UTC  CROP  P03 P03_c02.jpg scan_box=375,595,618,748 size=700x441
2026-12-02 12:05:53 UTC  CROP  P03 P03_c03.jpg scan_box=1403,470,1616,558 size=700x289
2026-12-02 12:05:53 UTC  CROP  P04 P04_c01.jpg scan_box=692,838,859,911 size=700x306
2026-12-02 12:05:53 UTC  CROP  P07 P07_c01.jpg scan_box=696,1099,900,1184 size=700x292
2026-12-02 12:05:53 UTC  CROP  P08 P08_c01.jpg scan_box=1375,1226,1591,1301 size=700x243
2026-12-02 12:05:53 UTC  CROP  P09 P09_c01.jpg scan_box=1340,1306,1553,1379 size=700x240
2026-12-02 12:05:54 UTC  CROP  P10 P10_c01.jpg scan_box=779,1412,851,1501 size=566x700
2026-12-02 12:05:54 UTC  CROP  P11 P11_c01.jpg scan_box=614,1629,780,1730 size=700x426
2026-12-02 12:05:54 UTC  CROP  P11 P11_c02.jpg scan_box=874,1573,1061,1723 size=700x561
2026-12-02 12:05:54 UTC  CROP  P13 P13_c01.jpg scan_box=722,1739,1282,1823 size=700x105 on=G05
2026-12-02 12:05:54 UTC  CROP  P14 P14_c01.jpg scan_box=548,1862,777,1935 size=700x223
2026-12-02 12:05:55 UTC  CROP  P15 P15_c01.jpg scan_box=629,1935,837,2013 size=700x262
2026-12-02 12:05:55 UTC  CROP  P15 P15_c02.jpg scan_box=1069,1914,1278,1995 size=700x271
2026-12-02 12:05:55 UTC  CROP  P18 P18_c01.jpg scan_box=1067,2096,1201,2183 size=700x454
2026-12-02 12:07:07 UTC  READINGS  places=15 letters=30 seen_sha256=282af255b8de27f2025da04575c68bd5b0d2c797ef9b6ff040ec965327c13dbf
2026-12-02 12:08:05 UTC  CROP  P03 P03_c04.jpg scan_box=830,474,1044,565 size=700x298
2026-12-02 12:08:05 UTC  CROP  P03 P03_c05.jpg scan_box=1150,562,1350,650 size=700x308
2026-12-02 12:08:05 UTC  CROP  P04 P04_c02.jpg scan_box=869,781,1021,836 size=700x253
2026-12-02 12:08:05 UTC  CROP  P03 P03_c06.jpg scan_box=673,386,832,480 size=700x414
2026-12-02 12:10:22 UTC  APPLY  places=15 changed=2 page_sha256=e73ec988eb48cd2f7b3f0b643dc6b545d68d49c935b55b432cf237110da19817 answers_sha256=ca043ad4935b71dc578ba945112dbe37596fea65decfd56faa64788a4a6f6544 unknown_commands=0
2026-12-02 12:10:22 UTC  DONE  all conditions hold
2026-12-02 12:41:05 UTC  APPLY  places=15 changed=3 page_sha256=dc7d87a5174cf1e5462eb7f9405f242c09858e5140b8a1242693f32b167c0620 answers_sha256=9af12c675b11055bcfc46b4b9408495ab9bf766f80f8d18efbc7b7b3c4d9a200 unknown_commands=0
2026-12-02 12:41:05 UTC  DONE  all conditions hold
2026-12-02 12:42:27 UTC  DONE  all conditions hold
```
