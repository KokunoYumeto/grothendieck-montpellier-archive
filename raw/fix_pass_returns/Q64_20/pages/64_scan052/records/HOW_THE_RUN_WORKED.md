# How the run worked: Q64_20_64_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_20_64_052

Page: cote 64, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 14:53:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:49:27 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-03 14:50:13 UTC  CROP  P01 P01_c01.jpg scan_box=695,47,964,128 size=700x211
2026-12-03 14:50:13 UTC  CROP  P02 P02_c01.jpg scan_box=954,420,1217,480 size=700x160
2026-12-03 14:50:13 UTC  CROP  P03 P03_c01.jpg scan_box=361,562,474,633 size=700x440
2026-12-03 14:50:13 UTC  CROP  P05 P05_c01.jpg scan_box=791,718,965,805 size=700x350
2026-12-03 14:50:14 UTC  CROP  P08 P08_c01.jpg scan_box=652,1130,710,1184 size=700x652
2026-12-03 14:50:14 UTC  CROP  P09 P09_c01.jpg scan_box=322,1217,422,1324 size=654x700
2026-12-03 14:50:14 UTC  CROP  P11 P11_c01.jpg scan_box=335,1575,453,1628 size=700x314
2026-12-03 14:50:14 UTC  CROP  P12 P12_c01.jpg scan_box=324,1667,675,1746 size=700x158
2026-12-03 14:50:15 UTC  CROP  P13 P13_c01.jpg scan_box=883,1635,1079,1692 size=700x204
2026-12-03 14:50:15 UTC  CROP  P14 P14_c01.jpg scan_box=1264,1595,1632,1673 size=700x148
2026-12-03 14:50:15 UTC  CROP  P15 P15_c01.jpg scan_box=350,1851,503,1955 size=700x476
2026-12-03 14:50:15 UTC  CROP  P15 P15_c02.jpg scan_box=507,1838,623,1929 size=700x549
2026-12-03 14:50:15 UTC  CROP  P16 P16_c01.jpg scan_box=342,2225,980,2331 size=700x116
2026-12-03 14:50:16 UTC  CROP  X01 X01_c01.jpg scan_box=1230,1310,1564,1384 size=700x155 on=G03
2026-12-03 14:51:28 UTC  READINGS  places=12 letters=24 seen_sha256=7bba1f4b404921d40dcf22d7e7e335e0980cba8156cc26e243078731496d9f7a
2026-12-03 14:53:42 UTC  APPLY  places=12 changed=8 page_sha256=3b08c6002352969a2d1cd28c0a81f5fd6aa014f165d33410817076a78d7c4ed0 answers_sha256=b88cbf50babda5d4f997beb0551e6c2794ee83a7bee42f57c2da685a286c7970 unknown_commands=0
2026-12-03 14:53:42 UTC  DONE  all conditions hold
```
