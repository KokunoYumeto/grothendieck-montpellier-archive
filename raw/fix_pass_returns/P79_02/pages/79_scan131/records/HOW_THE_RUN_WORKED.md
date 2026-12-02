# How the run worked: P79_02_79_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_02_79_131

Page: cote 79, scan 131. Written by tools/done.py from out/progress.log, 2026-12-02 08:24:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:01:18 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=14
2026-12-02 08:02:48 UTC  CROP  P01 P01_c01.jpg scan_box=480,74,746,205 size=700x345
2026-12-02 08:02:49 UTC  CROP  P01 P01_c02.jpg scan_box=841,107,1458,205 size=700x111
2026-12-02 08:02:49 UTC  CROP  P02 P02_c01.jpg scan_box=416,214,741,303 size=700x192
2026-12-02 08:02:49 UTC  CROP  P03 P03_c01.jpg scan_box=583,292,1218,452 size=700x176
2026-12-02 08:02:49 UTC  CROP  P04 P04_c01.jpg scan_box=225,467,354,565 size=700x532
2026-12-02 08:02:49 UTC  CROP  P05 P05_c01.jpg scan_box=469,546,778,663 size=700x265
2026-12-02 08:02:49 UTC  CROP  P05 P05_c02.jpg scan_box=824,551,1373,668 size=700x149
2026-12-02 08:02:49 UTC  CROP  P05 P05_c03.jpg scan_box=1163,673,1576,801 size=700x217
2026-12-02 08:02:50 UTC  CROP  P09 P09_c01.jpg scan_box=626,1074,832,1158 size=700x285
2026-12-02 08:02:50 UTC  CROP  P09 P09_c02.jpg scan_box=1229,1068,1566,1162 size=700x195
2026-12-02 08:02:50 UTC  CROP  P09 P09_c03.jpg scan_box=834,1373,1302,1471 size=700x147
2026-12-02 08:02:50 UTC  CROP  P10 P10_c01.jpg scan_box=898,1633,1253,1758 size=700x246
2026-12-02 08:02:50 UTC  CROP  P11 P11_c01.jpg scan_box=593,1767,747,1845 size=700x355
2026-12-02 08:02:50 UTC  CROP  P12 P12_c01.jpg scan_box=1037,1841,1147,1910 size=700x439
2026-12-02 08:02:50 UTC  CROP  P13 P13_c01.jpg scan_box=1447,1905,1529,1986 size=700x691
2026-12-02 08:02:51 UTC  CROP  P15 P15_c01.jpg scan_box=15,279,363,606 size=700x658 on=page.jpg
2026-12-02 08:02:51 UTC  CROP  P16 P16_c01.jpg scan_box=1296,1347,1661,1572 size=700x432 on=G03
2026-12-02 08:04:55 UTC  READINGS  places=12 letters=24 seen_sha256=4957f63c08b5fce2fe413ab7ae866dcc1122f5933e7a6a7bd42dc28da1c18e77
2026-12-02 08:07:07 UTC  APPLY  places=12 changed=10 page_sha256=9743b8d7fa95b151cddb5c0f6266b979ad5fe5d4adbe40d058021da795b5501b answers_sha256=bae8dbb5c6557ef0a4ffa46cf997270938c9e04edb7eb10453392c5d468fdca8 unknown_commands=0
2026-12-02 08:07:07 UTC  DONE  all conditions hold
2026-12-02 08:24:48 UTC  DONE  all conditions hold
```
