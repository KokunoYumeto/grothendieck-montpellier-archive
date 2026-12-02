# How the run worked: Q101_05_101_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_05_101_030

Page: cote 101, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:13 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-02 11:46:39 UTC  CROP  P01 P01_c01.jpg scan_box=510,89,727,171 size=700x265
2026-12-02 11:46:40 UTC  CROP  P05 P05_c01.jpg scan_box=574,339,787,449 size=700x362
2026-12-02 11:46:40 UTC  CROP  P06 P06_c01.jpg scan_box=263,451,375,555 size=700x650
2026-12-02 11:46:40 UTC  CROP  P09 P09_c01.jpg scan_box=491,672,661,790 size=700x486
2026-12-02 11:46:40 UTC  CROP  P09 P09_c02.jpg scan_box=1121,673,1217,826 size=439x700
2026-12-02 11:46:41 UTC  CROP  P09 P09_c03.jpg scan_box=1330,666,1581,806 size=700x390
2026-12-02 11:46:41 UTC  CROP  P11 P11_c01.jpg scan_box=1049,968,1133,1053 size=692x700
2026-12-02 11:46:41 UTC  CROP  P11 P11_c02.jpg scan_box=1364,939,1604,1049 size=700x321
2026-12-02 11:46:41 UTC  CROP  P12 P12_c01.jpg scan_box=341,1037,577,1161 size=700x368
2026-12-02 11:46:42 UTC  CROP  P12 P12_c02.jpg scan_box=581,1033,920,1169 size=700x281
2026-12-02 11:46:42 UTC  CROP  P13 P13_c01.jpg scan_box=1055,1048,1155,1177 size=543x700
2026-12-02 11:46:42 UTC  CROP  P14 P14_c01.jpg scan_box=1441,1288,1728,1400 size=700x273
2026-12-02 11:46:42 UTC  CROP  P14 P14_c02.jpg scan_box=313,1361,552,1453 size=700x269
2026-12-02 11:46:43 UTC  CROP  P15 P15_c01.jpg scan_box=268,1596,722,1701 size=700x162
2026-12-02 11:46:43 UTC  CROP  P15 P15_c02.jpg scan_box=1010,1591,1156,1707 size=700x556
2026-12-02 11:46:43 UTC  CROP  P15 P15_c03.jpg scan_box=1380,1565,1726,1750 size=700x374 on=page.jpg
2026-12-02 11:46:44 UTC  CROP  P16 P16_c01.jpg scan_box=1437,1838,1573,1928 size=700x463
2026-12-02 11:46:44 UTC  CROP  P18 P18_c01.jpg scan_box=19,696,204,1380 size=189x700 on=page.jpg
2026-12-02 11:46:44 UTC  CROP  P18 P18_c02.jpg scan_box=19,15,204,708 size=187x700 on=page.jpg
2026-12-02 11:46:44 UTC  CROP  P19 P19_c01.jpg scan_box=176,625,267,1321 size=92x700 on=page.jpg
2026-12-02 11:46:44 UTC  CROP  P20 P20_c01.jpg scan_box=15,1588,346,2147 size=414x700 on=page.jpg
2026-12-02 11:48:38 UTC  READINGS  places=17 letters=34 seen_sha256=43a54a5619d939a1125a6dab863070a15199729b9d508f5529bd5910587b957f
2026-12-02 11:53:26 UTC  APPLY  places=17 changed=7 page_sha256=084c894ccae7f68be451d279edb90193dc4a09c075771e14b3b5220c71a456ca answers_sha256=3c822c9e2c9191ca02f33362e5498ffc16a0ac2b5d4d28dd28d8b8b0d757088c unknown_commands=0
2026-12-02 11:53:26 UTC  DONE  all conditions hold
2026-12-02 12:05:18 UTC  DONE  all conditions hold
```
