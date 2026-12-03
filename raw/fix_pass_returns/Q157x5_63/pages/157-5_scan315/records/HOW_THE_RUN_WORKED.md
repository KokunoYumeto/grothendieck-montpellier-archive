# How the run worked: Q157x5_63_157-5_315

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_63_157-5_315

Page: cote 157-5, scan 315. Written by tools/done.py from out/progress.log, 2026-12-03 15:18:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:16 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=33
2026-12-03 15:13:12 UTC  CROP  P01 P01_c01.jpg scan_box=112,72,557,389 size=700x499
2026-12-03 15:13:13 UTC  CROP  P02 P02_c01.jpg scan_box=623,157,1105,241 size=700x122
2026-12-03 15:13:13 UTC  CROP  P03 P03_c01.jpg scan_box=1183,449,1634,650 size=700x312
2026-12-03 15:13:13 UTC  CROP  P05 P05_c01.jpg scan_box=979,760,1242,869 size=700x290
2026-12-03 15:13:14 UTC  CROP  P12 P12_c01.jpg scan_box=615,1040,1129,1160 size=700x163
2026-12-03 15:13:14 UTC  CROP  P13 P13_c01.jpg scan_box=250,1174,689,1277 size=700x164
2026-12-03 15:13:14 UTC  CROP  P14 P14_c01.jpg scan_box=703,1305,1179,1412 size=700x157
2026-12-03 15:13:15 UTC  CROP  P16 P16_c01.jpg scan_box=974,1374,1362,1490 size=700x209
2026-12-03 15:13:15 UTC  CROP  P17 P17_c01.jpg scan_box=656,1517,1149,1663 size=700x207
2026-12-03 15:13:15 UTC  CROP  P20 P20_c01.jpg scan_box=468,1753,999,1883 size=700x171
2026-12-03 15:13:15 UTC  CROP  P21 P21_c01.jpg scan_box=704,1845,951,1942 size=700x275
2026-12-03 15:13:16 UTC  CROP  P24 P24_c01.jpg scan_box=774,2027,968,2101 size=700x267
2026-12-03 15:13:16 UTC  CROP  P25 P25_c01.jpg scan_box=264,2149,432,2247 size=700x408
2026-12-03 15:13:16 UTC  CROP  P29 P29_c01.jpg scan_box=478,2192,784,2286 size=700x215
2026-12-03 15:13:17 UTC  CROP  P30 P30_c01.jpg scan_box=784,2129,1147,2240 size=700x214
2026-12-03 15:13:17 UTC  CROP  P31 P31_c01.jpg scan_box=548,2251,741,2334 size=700x301
2026-12-03 15:14:36 UTC  READINGS  places=16 letters=16 seen_sha256=3ebf533d50f38a5ebe8d412b3ccd033f518f71ebd4fdf28055c3bac87fdfa3cd
2026-12-03 15:15:04 UTC  CROP  P02 P02_c02.jpg scan_box=1329,44,1665,143 size=700x206 on=G02
2026-12-03 15:15:04 UTC  CROP  P30 P30_c02.jpg scan_box=984,2160,1127,2211 size=700x250
2026-12-03 15:18:45 UTC  APPLY  places=16 changed=10 page_sha256=8d9fd854b8460faeaebfc8081ca051399ee049519f810c403c323bfbdebb57cb answers_sha256=b44a4cb033d89f34a9b1f1de1ba6a71a99f5d4e61011ad613f4d98c62005a4ef unknown_commands=0
2026-12-03 15:18:45 UTC  DONE  all conditions hold
```
