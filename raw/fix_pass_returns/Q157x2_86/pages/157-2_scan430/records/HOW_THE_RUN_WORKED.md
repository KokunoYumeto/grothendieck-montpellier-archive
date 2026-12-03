# How the run worked: Q157x2_86_157-2_430

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_86_157-2_430

Page: cote 157-2, scan 430. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:06:00 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-03 17:07:14 UTC  CROP  P01 P01_c01.jpg scan_box=1309,170,1653,238 size=700x138
2026-12-03 17:07:14 UTC  CROP  P01 P01_c02.jpg scan_box=1316,254,1504,334 size=700x298
2026-12-03 17:07:14 UTC  CROP  P01 P01_c03.jpg scan_box=1080,301,1258,365 size=700x252
2026-12-03 17:07:14 UTC  CROP  P01 P01_c04.jpg scan_box=445,234,525,321 size=644x700
2026-12-03 17:07:15 UTC  CROP  P02 P02_c01.jpg scan_box=534,543,797,640 size=700x258
2026-12-03 17:07:15 UTC  CROP  P03 P03_c01.jpg scan_box=437,674,510,748 size=691x700
2026-12-03 17:07:15 UTC  CROP  P05 P05_c01.jpg scan_box=296,832,368,902 size=700x681
2026-12-03 17:07:15 UTC  CROP  P05 P05_c02.jpg scan_box=620,815,777,910 size=700x424
2026-12-03 17:07:16 UTC  CROP  P07 P07_c01.jpg scan_box=1356,748,1563,827 size=700x267
2026-12-03 17:07:16 UTC  CROP  P09 P09_c01.jpg scan_box=1212,1443,1421,1541 size=700x328
2026-12-03 17:07:16 UTC  CROP  P13 P13_c01.jpg scan_box=741,1893,843,1969 size=700x522
2026-12-03 17:07:16 UTC  CROP  P14 P14_c01.jpg scan_box=792,1997,912,2070 size=700x426
2026-12-03 17:07:17 UTC  CROP  P16 P16_c01.jpg scan_box=644,2055,867,2166 size=700x348
2026-12-03 17:07:17 UTC  CROP  P17 P17_c01.jpg scan_box=1100,2229,1599,2300 size=700x100
2026-12-03 17:07:17 UTC  CROP  X01 X01_c01.jpg scan_box=694,1005,921,1097 size=700x284 on=G03
2026-12-03 17:09:07 UTC  READINGS  places=10 letters=10 seen_sha256=39c3e6b68243b434c83994daf1e71d86da1e0203c9fb1b4b5caac3c6df62ce73
2026-12-03 17:10:17 UTC  CROP  P01 P01_c05.jpg scan_box=317,331,396,397 size=700x585
2026-12-03 17:11:11 UTC  APPLY  places=10 changed=11 page_sha256=82d6270ee6de92ad6b33bdbe5d25085d8df2fe99d673deb66dd7f8907c25d6b9 answers_sha256=52724c5fc7e368d90f66a55af3bd94ee9f901de6cbb090b519001e89e95d376d unknown_commands=0
2026-12-03 17:11:11 UTC  DONE  all conditions hold
2026-12-03 17:19:56 UTC  DONE  all conditions hold
```
