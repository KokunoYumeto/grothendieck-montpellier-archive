# How the run worked: Q157x4_65_157-4_327

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_65_157-4_327

Page: cote 157-4, scan 327. Written by tools/done.py from out/progress.log, 2026-12-03 16:17:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:19 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-03 16:02:31 UTC  CROP  P01 P01_c01.jpg scan_box=392,392,538,484 size=700x441
2026-12-03 16:02:31 UTC  CROP  P03 P03_c01.jpg scan_box=294,912,376,979 size=700x572
2026-12-03 16:02:31 UTC  CROP  P05 P05_c01.jpg scan_box=518,1200,736,1312 size=700x360
2026-12-03 16:02:31 UTC  CROP  P06 P06_c01.jpg scan_box=1368,1016,1668,1236 size=700x513 on=page.jpg
2026-12-03 16:02:31 UTC  CROP  P07 P07_c01.jpg scan_box=855,1265,1047,1363 size=700x357
2026-12-03 16:02:32 UTC  CROP  P11 P11_c01.jpg scan_box=689,1599,852,1676 size=700x331
2026-12-03 16:02:32 UTC  CROP  P17 P17_c01.jpg scan_box=461,2009,937,2331 size=700x474
2026-12-03 16:02:32 UTC  CROP  P17 P17_c02.jpg scan_box=914,1984,1199,2326 size=583x700
2026-12-03 16:02:32 UTC  CROP  P18 P18_c01.jpg scan_box=1294,2155,1486,2250 size=700x346
2026-12-03 16:03:40 UTC  READINGS  places=8 letters=8 seen_sha256=a702d474cd7dc1585098d27e7fe5dcb663ecadac689e3193cde62550717ffd04
2026-12-03 16:05:03 UTC  CROP  P17 P17_c03.jpg scan_box=841,2188,911,2267 size=620x700
2026-12-03 16:05:03 UTC  CROP  P17 P17_c04.jpg scan_box=568,2086,645,2172 size=627x700
2026-12-03 16:05:38 UTC  APPLY  places=8 changed=7 page_sha256=941dc03460d675749a0a98bd1804e92847ded48ef328c7faa411ee641313c924 answers_sha256=ccec0f5bc3968d2898d2731de3e6e10b26874912a22fd1bd8ca71d2b700bd0c1 unknown_commands=0
2026-12-03 16:05:38 UTC  DONE  all conditions hold
2026-12-03 16:17:14 UTC  DONE  all conditions hold
```
