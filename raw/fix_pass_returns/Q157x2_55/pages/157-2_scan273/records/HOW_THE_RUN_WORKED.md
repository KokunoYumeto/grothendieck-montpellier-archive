# How the run worked: Q157x2_55_157-2_273

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_55_157-2_273

Page: cote 157-2, scan 273. Written by tools/done.py from out/progress.log, 2026-12-03 18:14:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:23 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=16
2026-12-03 18:11:24 UTC  CROP  P01 P01_c01.jpg scan_box=239,164,297,233 size=588x700
2026-12-03 18:11:24 UTC  CROP  P02 P02_c01.jpg scan_box=518,169,761,227 size=700x167
2026-12-03 18:11:25 UTC  CROP  P03 P03_c01.jpg scan_box=378,339,456,423 size=650x700
2026-12-03 18:11:25 UTC  CROP  P04 P04_c01.jpg scan_box=962,294,1132,389 size=700x391
2026-12-03 18:11:25 UTC  CROP  P05 P05_c01.jpg scan_box=1476,325,1641,386 size=700x259
2026-12-03 18:11:25 UTC  CROP  P07 P07_c01.jpg scan_box=625,504,1041,578 size=700x125
2026-12-03 18:11:25 UTC  CROP  P10 P10_c01.jpg scan_box=1275,1491,1496,1563 size=700x228
2026-12-03 18:11:26 UTC  CROP  P12 P12_c01.jpg scan_box=1273,1745,1482,1824 size=700x265
2026-12-03 18:11:26 UTC  CROP  P13 P13_c01.jpg scan_box=996,1916,1135,1987 size=700x358
2026-12-03 18:11:26 UTC  CROP  P11 P11_c01.jpg scan_box=835,1755,914,1811 size=700x496
2026-12-03 18:12:26 UTC  READINGS  places=9 letters=9 seen_sha256=c03bebeebf4a39d4d34508339da8f53d6108352bcca09feafe7aa8711f1fdfc2
2026-12-03 18:13:31 UTC  CROP  P07 P07_c02.jpg scan_box=1193,491,1330,558 size=700x342
2026-12-03 18:13:31 UTC  CROP  X01 X01_c01.jpg scan_box=407,269,572,323 size=700x229 on=G01
2026-12-03 18:13:31 UTC  CROP  X02 X02_c01.jpg scan_box=1270,1571,1500,1639 size=700x207 on=G03
2026-12-03 18:14:16 UTC  APPLY  places=9 changed=6 page_sha256=128f5327983b4c5ae24050965ff15ec4f340761a0a3e1539631d9c72f564b4d3 answers_sha256=e3cc2f4fcbdf5840f50d7ba44925dd1e5e39238c230b4d8aa74906fa82190bfa unknown_commands=0
2026-12-03 18:14:17 UTC  DONE  all conditions hold
```
