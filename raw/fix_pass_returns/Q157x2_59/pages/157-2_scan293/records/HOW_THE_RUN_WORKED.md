# How the run worked: Q157x2_59_157-2_293

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_59_157-2_293

Page: cote 157-2, scan 293. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:52 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=37
2026-12-03 15:27:31 UTC  CROP  P01 P01_c01.jpg scan_box=1248,151,1550,219 size=700x158
2026-12-03 15:27:31 UTC  CROP  P02 P02_c01.jpg scan_box=854,208,947,272 size=700x482
2026-12-03 15:27:32 UTC  CROP  P03 P03_c01.jpg scan_box=1118,197,1359,287 size=700x261
2026-12-03 15:27:33 UTC  CROP  P05 P05_c01.jpg scan_box=1237,342,1354,413 size=700x425
2026-12-03 15:27:34 UTC  CROP  P10 P10_c01.jpg scan_box=1108,603,1340,659 size=700x169
2026-12-03 15:27:34 UTC  CROP  P11 P11_c01.jpg scan_box=1237,658,1526,751 size=700x225
2026-12-03 15:27:35 UTC  CROP  P15 P15_c01.jpg scan_box=256,1063,876,1196 size=700x150
2026-12-03 15:27:36 UTC  CROP  P22 P22_c01.jpg scan_box=1328,1403,1576,1489 size=700x243
2026-12-03 15:27:36 UTC  CROP  P24 P24_c01.jpg scan_box=664,1654,798,1727 size=700x381
2026-12-03 15:27:37 UTC  CROP  P25 P25_c01.jpg scan_box=266,1763,359,1836 size=700x549
2026-12-03 15:27:37 UTC  CROP  P26 P26_c01.jpg scan_box=587,1716,702,1770 size=700x329
2026-12-03 15:27:38 UTC  CROP  P30 P30_c01.jpg scan_box=1292,1752,1489,1833 size=700x288
2026-12-03 15:29:12 UTC  READINGS  places=12 letters=12 seen_sha256=898fade9016ee5488ac4a06918b40bcb06aca3da0356f4f8beb2405caafb0a8d
2026-12-03 15:30:50 UTC  CROP  P01 P01_c02.jpg scan_box=1254,163,1383,215 size=700x282
2026-12-03 15:32:38 UTC  APPLY  places=12 changed=8 page_sha256=9b7f96b863b30f87a3fca930cfe509778c850b16ed84bd7aa075cfc29e251c32 answers_sha256=b151c5576826878610d2a3ce296704f52a616b7e8d77ff5c873f674412ebcc9c unknown_commands=0
2026-12-03 15:32:38 UTC  DONE  all conditions hold
```
