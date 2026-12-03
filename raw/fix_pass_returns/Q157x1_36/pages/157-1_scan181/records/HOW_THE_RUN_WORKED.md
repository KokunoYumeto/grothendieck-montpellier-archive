# How the run worked: Q157x1_36_157-1_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_36_157-1_181

Page: cote 157-1, scan 181. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:52 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-03 15:15:49 UTC  CROP  P02 P02_c01.jpg scan_box=832,367,929,442 size=700x541 on=G01
2026-12-03 15:15:49 UTC  CROP  P03 P03_c01.jpg scan_box=1153,335,1241,414 size=700x628 on=G01
2026-12-03 15:15:49 UTC  CROP  P04 P04_c01.jpg scan_box=217,591,312,651 size=700x442 on=G02
2026-12-03 15:15:49 UTC  CROP  P06 P06_c01.jpg scan_box=772,714,924,776 size=700x286 on=G02
2026-12-03 15:15:50 UTC  CROP  P11 P11_c01.jpg scan_box=425,1579,566,1668 size=700x442 on=G04
2026-12-03 15:15:50 UTC  CROP  P11 P11_c02.jpg scan_box=788,1667,876,1761 size=655x700 on=G04
2026-12-03 15:15:50 UTC  CROP  P12 P12_c01.jpg scan_box=201,1824,302,1917 size=700x645 on=G04
2026-12-03 15:15:50 UTC  CROP  P13 P13_c01.jpg scan_box=740,1861,826,1941 size=700x651 on=G04
2026-12-03 15:15:50 UTC  CROP  P14 P14_c01.jpg scan_box=901,2082,983,2146 size=700x546 on=G05
2026-12-03 15:15:51 UTC  CROP  P16 P16_c01.jpg scan_box=916,2206,1111,2343 size=700x492 on=G05
2026-12-03 15:15:51 UTC  CROP  P16 P16_c02.jpg scan_box=1307,2217,1666,2338 size=700x236 on=G05
2026-12-03 15:16:55 UTC  CROP  X01 X01_c01.jpg scan_box=1123,266,1311,341 size=700x279 on=G01
2026-12-03 15:17:22 UTC  READINGS  places=9 letters=9 seen_sha256=3cd54cd7beac88f392f5077e839cd402d46f4c2bb822279691a3402d82825c7a
2026-12-03 15:18:32 UTC  CROP  P07 P07_c01.jpg scan_box=1334,858,1431,919 size=700x440 on=G02
2026-12-03 15:18:32 UTC  CROP  X02 X02_c01.jpg scan_box=825,1061,898,1124 size=700x604 on=G03
2026-12-03 15:20:17 UTC  APPLY  places=9 changed=6 page_sha256=6da4d88b922212b002ad15277e2ed857a88478bdc4b13ae9dead90a24a7b9a7c answers_sha256=da272a525ca8a234ca483bc828721a34fcc7828ef818ed4aa008e5d5defb493d unknown_commands=0
2026-12-03 15:20:17 UTC  DONE  all conditions hold
```
