# How the run worked: Q156x2_03_156-2_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_03_156-2_013

Page: cote 156-2, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:31 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=9
2026-12-03 15:18:43 UTC  CROP  P01 P01_c01.jpg scan_box=617,35,709,125 size=700x685
2026-12-03 15:18:44 UTC  CROP  P02 P02_c01.jpg scan_box=612,138,1218,277 size=700x161
2026-12-03 15:18:44 UTC  CROP  P02 P02_c02.jpg scan_box=237,600,1155,744 size=700x110
2026-12-03 15:18:44 UTC  CROP  P02 P02_c03.jpg scan_box=1115,564,1665,724 size=700x204 on=page.jpg
2026-12-03 15:18:44 UTC  CROP  P03 P03_c01.jpg scan_box=231,1694,343,1808 size=688x700
2026-12-03 15:18:45 UTC  CROP  P05 P05_c01.jpg scan_box=206,1857,376,1943 size=700x354
2026-12-03 15:18:45 UTC  CROP  P06 P06_c01.jpg scan_box=653,1829,797,1904 size=700x365
2026-12-03 15:18:45 UTC  CROP  P07 P07_c01.jpg scan_box=896,1825,1077,1905 size=700x309
2026-12-03 15:18:45 UTC  CROP  P08 P08_c01.jpg scan_box=446,2017,878,2102 size=700x138
2026-12-03 15:18:46 UTC  CROP  P09 P09_c01.jpg scan_box=605,2101,964,2188 size=700x170
2026-12-03 15:18:46 UTC  CROP  P10 P10_c01.jpg scan_box=996,2082,1238,2168 size=700x249
2026-12-03 15:18:46 UTC  CROP  P11 P11_c01.jpg scan_box=1291,2073,1514,2157 size=700x264
2026-12-03 15:18:46 UTC  CROP  P12 P12_c01.jpg scan_box=1496,2162,1654,2262 size=700x443
2026-12-03 15:18:46 UTC  CROP  P13 P13_c01.jpg scan_box=55,1109,554,1341 size=700x325 on=page.jpg
2026-12-03 15:20:49 UTC  READINGS  places=12 letters=24 seen_sha256=ae4be6583ab4af109cf9d1b6369fb147f62aeac9adfb47b24b738b631f00c85b
2026-12-03 15:23:01 UTC  CROP  X01 X01_c01.jpg scan_box=178,1950,643,2080 size=700x196 on=G03
2026-12-03 15:23:02 UTC  CROP  X02 X02_c01.jpg scan_box=174,2006,466,2130 size=700x297 on=G03
2026-12-03 15:24:51 UTC  APPLY  places=12 changed=9 page_sha256=983e935c8b5111e90049487a6a4b0d011616bfd15c2e33a7989715f30b6fe62a answers_sha256=1d86dc502441e9f9cddf3dd911f7a3d2449dd6cfbec045084f6ce86900b5485a unknown_commands=0
2026-12-03 15:24:51 UTC  DONE  all conditions hold
```
