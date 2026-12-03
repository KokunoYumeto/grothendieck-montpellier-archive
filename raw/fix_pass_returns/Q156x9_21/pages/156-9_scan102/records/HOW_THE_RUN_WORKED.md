# How the run worked: Q156x9_21_156-9_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_21_156-9_102

Page: cote 156-9, scan 102. Written by tools/done.py from out/progress.log, 2026-12-03 11:51:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 13 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 5 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:09 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=20
2026-12-03 11:46:05 UTC  CROP  P01 P01_c01.jpg scan_box=699,113,830,218 size=700x561
2026-12-03 11:46:05 UTC  CROP  P02 P02_c01.jpg scan_box=263,288,351,388 size=616x700
2026-12-03 11:46:05 UTC  CROP  P04 P04_c01.jpg scan_box=564,621,871,691 size=700x160
2026-12-03 11:46:06 UTC  CROP  P05 P05_c01.jpg scan_box=533,725,762,863 size=700x422
2026-12-03 11:46:06 UTC  CROP  P05 P05_c02.jpg scan_box=1037,688,1268,806 size=700x358
2026-12-03 11:46:06 UTC  CROP  P06 P06_c01.jpg scan_box=273,1127,401,1223 size=700x525
2026-12-03 11:46:06 UTC  CROP  P07 P07_c01.jpg scan_box=1384,1031,1619,1156 size=700x372
2026-12-03 11:46:06 UTC  CROP  P08 P08_c01.jpg scan_box=978,1278,1103,1376 size=700x549
2026-12-03 11:46:07 UTC  CROP  P09 P09_c01.jpg scan_box=406,1438,826,1553 size=700x192
2026-12-03 11:46:07 UTC  CROP  P10 P10_c01.jpg scan_box=1253,1486,1613,1609 size=700x239
2026-12-03 11:46:07 UTC  CROP  P11 P11_c01.jpg scan_box=523,1655,923,1743 size=700x154
2026-12-03 11:46:07 UTC  CROP  P12 P12_c01.jpg scan_box=635,1775,957,1870 size=700x207
2026-12-03 11:46:07 UTC  CROP  P13 P13_c01.jpg scan_box=404,1882,698,1975 size=700x221
2026-12-03 11:46:08 UTC  CROP  P14 P14_c01.jpg scan_box=1404,1843,1615,1926 size=700x275
2026-12-03 11:46:08 UTC  CROP  P15 P15_c01.jpg scan_box=759,2042,886,2141 size=700x546
2026-12-03 11:46:08 UTC  CROP  P15 P15_c02.jpg scan_box=1154,1987,1313,2088 size=700x445
2026-12-03 11:46:08 UTC  CROP  P16 P16_c01.jpg scan_box=290,2161,396,2231 size=700x462
2026-12-03 11:46:08 UTC  CROP  P17 P17_c01.jpg scan_box=1341,2086,1411,2159 size=671x700
2026-12-03 11:46:09 UTC  CROP  P18 P18_c01.jpg scan_box=573,2216,658,2273 size=700x469
2026-12-03 11:46:09 UTC  CROP  P19 P19_c01.jpg scan_box=1318,2178,1490,2250 size=700x293
2026-12-03 11:46:09 UTC  CROP  P20 P20_c01.jpg scan_box=523,2258,654,2341 size=700x444
2026-12-03 11:47:23 UTC  READINGS  places=19 letters=34 seen_sha256=dacdf5e4444d551ebce70e50cfdb935b1c74e662aba0ab741b66545acee22cbf
2026-12-03 11:51:22 UTC  APPLY  places=19 changed=16 page_sha256=a260e4b585e14695ede5162b16ae5cb48d13a467e2b826079d6f8ac18468da60 answers_sha256=a34f0264cdb38de36389bf851c29420a8157b954845f0a8218f2a9367b744cd9 unknown_commands=0
2026-12-03 11:51:22 UTC  DONE  all conditions hold
```
