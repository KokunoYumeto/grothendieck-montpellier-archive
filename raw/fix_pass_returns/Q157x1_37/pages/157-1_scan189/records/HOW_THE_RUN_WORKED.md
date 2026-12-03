# How the run worked: Q157x1_37_157-1_189

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_37_157-1_189

Page: cote 157-1, scan 189. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:34 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=24
2026-12-03 15:45:07 UTC  CROP  P01 P01_c01.jpg scan_box=1135,338,1283,530 size=540x700
2026-12-03 15:45:07 UTC  CROP  P04 P04_c01.jpg scan_box=495,885,964,995 size=700x164
2026-12-03 15:45:07 UTC  CROP  P04 P04_c02.jpg scan_box=251,919,427,1032 size=700x449
2026-12-03 15:45:07 UTC  CROP  P05 P05_c01.jpg scan_box=1204,1170,1466,1267 size=700x259
2026-12-03 15:45:08 UTC  CROP  P06 P06_c01.jpg scan_box=1021,1297,1213,1385 size=700x321
2026-12-03 15:45:08 UTC  CROP  P09 P09_c01.jpg scan_box=893,1519,1067,1627 size=700x434
2026-12-03 15:45:08 UTC  CROP  P10 P10_c01.jpg scan_box=695,1637,1009,1737 size=700x223
2026-12-03 15:45:08 UTC  CROP  P12 P12_c01.jpg scan_box=890,1636,1648,1766 size=700x120
2026-12-03 15:45:09 UTC  CROP  P13 P13_c01.jpg scan_box=1407,1680,1660,1759 size=700x219
2026-12-03 15:45:09 UTC  CROP  P14 P14_c01.jpg scan_box=220,1925,575,2074 size=700x294
2026-12-03 15:45:09 UTC  CROP  P16 P16_c01.jpg scan_box=674,1981,818,2059 size=700x379
2026-12-03 15:45:09 UTC  CROP  P20 P20_c01.jpg scan_box=1057,2017,1666,2133 size=700x133
2026-12-03 15:45:10 UTC  CROP  P21 P21_c01.jpg scan_box=613,2123,1188,2231 size=700x131
2026-12-03 15:45:10 UTC  CROP  P23 P23_c01.jpg scan_box=1299,2148,1627,2241 size=700x198
2026-12-03 15:45:10 UTC  CROP  P25 P25_c01.jpg scan_box=21,1865,458,2340 size=644x700 on=G03
2026-12-03 15:46:09 UTC  CROP  P12 P12_c02.jpg scan_box=1192,1638,1510,1709 size=700x156
2026-12-03 15:46:09 UTC  CROP  P22 P22_c01.jpg scan_box=1278,2093,1575,2163 size=700x165
2026-12-03 15:46:09 UTC  CROP  P25 P25_c02.jpg scan_box=176,1826,621,2148 size=700x507 on=G03
2026-12-03 15:48:08 UTC  READINGS  places=15 letters=15 seen_sha256=34cc2ea4bbe286767fa43045d038938d76e73eb598b3500e7726f96d2f9f80e2
2026-12-03 15:52:12 UTC  CROP  X02 X02_c01.jpg scan_box=1313,2123,1630,2243 size=700x265 on=G03
2026-12-03 15:53:23 UTC  APPLY  places=15 changed=13 page_sha256=b11bfff93045dedd6fc691952dfb638a0ed44d1198faceb3cf661468a0c0b64b answers_sha256=a21a7eaf327ba4ebd8c1d59db56b57661a27aff1188e3031151e3e48281a9fec unknown_commands=0
2026-12-03 15:53:24 UTC  DONE  all conditions hold
2026-12-03 16:05:37 UTC  DONE  all conditions hold
```
