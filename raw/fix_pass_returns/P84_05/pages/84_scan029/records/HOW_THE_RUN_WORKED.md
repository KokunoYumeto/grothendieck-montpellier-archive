# How the run worked: P84_05_84_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_05_84_029

Page: cote 84, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:05 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=24
2026-12-02 08:23:17 UTC  CROP  P01 P01_c01.jpg scan_box=537,42,739,119 size=700x267
2026-12-02 08:23:17 UTC  CROP  P02 P02_c01.jpg scan_box=742,314,804,412 size=443x700
2026-12-02 08:23:17 UTC  CROP  P04 P04_c01.jpg scan_box=859,568,1006,654 size=700x410
2026-12-02 08:23:17 UTC  CROP  P04 P04_c02.jpg scan_box=1021,555,1291,650 size=700x246
2026-12-02 08:23:17 UTC  CROP  P05 P05_c01.jpg scan_box=242,713,504,826 size=700x302
2026-12-02 08:23:17 UTC  CROP  P08 P08_c01.jpg scan_box=985,978,1224,1095 size=700x343
2026-12-02 08:23:18 UTC  CROP  P09 P09_c01.jpg scan_box=981,1212,1204,1288 size=700x239
2026-12-02 08:23:18 UTC  CROP  P15 P15_c01.jpg scan_box=1006,1494,1313,1590 size=700x219
2026-12-02 08:23:18 UTC  CROP  P15 P15_c02.jpg scan_box=1343,1495,1589,1586 size=700x259
2026-12-02 08:23:18 UTC  CROP  P16 P16_c01.jpg scan_box=207,1665,573,1759 size=700x180
2026-12-02 08:23:18 UTC  CROP  P18 P18_c01.jpg scan_box=905,1835,1017,1917 size=700x512
2026-12-02 08:23:19 UTC  CROP  P20 P20_c01.jpg scan_box=1108,1931,1368,2031 size=700x269
2026-12-02 08:23:19 UTC  CROP  P22 P22_c01.jpg scan_box=994,2116,1234,2193 size=700x225
2026-12-02 08:23:19 UTC  CROP  P23 P23_c01.jpg scan_box=1455,2127,1663,2213 size=700x289
2026-12-02 08:23:19 UTC  CROP  P22 P22_c02.jpg scan_box=996,2209,1215,2302 size=700x297 on=G06
2026-12-02 08:23:19 UTC  CROP  P20 P20_c02.jpg scan_box=640,1939,911,2028 size=700x230 on=G05
2026-12-02 08:25:35 UTC  READINGS  places=16 letters=31 seen_sha256=75341e55b28253b388b1e334655d46f5978fc7d97e2131e58de22acec1805899
2026-12-02 08:27:42 UTC  CROP  P08 P08_c02.jpg scan_box=1013,1037,1086,1084 size=700x451
2026-12-02 08:27:42 UTC  CROP  P08 P08_c03.jpg scan_box=1054,984,1139,1040 size=700x461
2026-12-02 08:27:42 UTC  CROP  P16 P16_c02.jpg scan_box=391,1667,562,1729 size=700x254
2026-12-02 08:27:42 UTC  CROP  P23 P23_c02.jpg scan_box=1568,2131,1665,2188 size=700x411
2026-12-02 08:31:01 UTC  APPLY  places=16 changed=8 page_sha256=02b07297339b9e76ab87f55601e298b0cbfb1bfac1ec20b0743b9326fc762430 answers_sha256=19f3396c28006d5d083b232e5f80f128c5a5354e82c27d5175b9850b53a15851 unknown_commands=0
2026-12-02 08:31:02 UTC  DONE  all conditions hold
```
