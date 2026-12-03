# How the run worked: Q156x7_19_156-7_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_19_156-7_102

Page: cote 156-7, scan 102. Written by tools/done.py from out/progress.log, 2026-12-03 19:49:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:32:43 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=27
2026-12-03 19:33:31 UTC  CROP  P01 P01_c01.jpg scan_box=1177,157,1467,238 size=700x196
2026-12-03 19:33:31 UTC  CROP  P02 P02_c01.jpg scan_box=219,263,321,326 size=700x432
2026-12-03 19:33:31 UTC  CROP  P03 P03_c01.jpg scan_box=970,242,1187,318 size=700x245
2026-12-03 19:33:31 UTC  CROP  P04 P04_c01.jpg scan_box=243,416,323,482 size=700x578
2026-12-03 19:33:31 UTC  CROP  P05 P05_c01.jpg scan_box=735,413,893,475 size=700x275
2026-12-03 19:33:31 UTC  CROP  P06 P06_c01.jpg scan_box=693,463,1140,520 size=700x89
2026-12-03 19:33:31 UTC  CROP  P09 P09_c01.jpg scan_box=1008,757,1622,849 size=700x105
2026-12-03 19:33:31 UTC  CROP  P10 P10_c01.jpg scan_box=762,844,841,929 size=651x700
2026-12-03 19:33:32 UTC  CROP  P11 P11_c01.jpg scan_box=233,965,499,1043 size=700x205
2026-12-03 19:33:32 UTC  CROP  P12 P12_c01.jpg scan_box=669,1100,826,1175 size=700x334
2026-12-03 19:33:32 UTC  CROP  P13 P13_c01.jpg scan_box=1079,1056,1589,1265 size=700x287
2026-12-03 19:33:32 UTC  CROP  P14 P14_c01.jpg scan_box=273,1251,594,1341 size=700x196
2026-12-03 19:33:32 UTC  CROP  P15 P15_c01.jpg scan_box=1200,1205,1553,1320 size=700x228
2026-12-03 19:33:32 UTC  CROP  P16 P16_c01.jpg scan_box=1243,1261,1648,1365 size=700x180
2026-12-03 19:33:32 UTC  CROP  P17 P17_c01.jpg scan_box=610,1431,711,1489 size=700x402
2026-12-03 19:33:33 UTC  CROP  P18 P18_c01.jpg scan_box=1116,1373,1542,1455 size=700x135
2026-12-03 19:33:33 UTC  CROP  P22 P22_c01.jpg scan_box=823,1821,949,1896 size=700x417
2026-12-03 19:33:33 UTC  CROP  P23 P23_c01.jpg scan_box=465,1920,556,1980 size=700x462
2026-12-03 19:33:33 UTC  CROP  P24 P24_c01.jpg scan_box=686,1946,1305,2042 size=700x109
2026-12-03 19:33:33 UTC  CROP  P27 P27_c01.jpg scan_box=1357,2042,1504,2136 size=700x448
2026-12-03 19:33:33 UTC  CROP  P28 P28_c01.jpg scan_box=34,1353,280,1767 size=416x700 on=G04
2026-12-03 19:34:31 UTC  CROP  X01 X01_c01.jpg scan_box=1019,772,1150,839 size=700x358 on=G02
2026-12-03 19:34:31 UTC  CROP  P15 P15_c02.jpg scan_box=1341,1200,1445,1283 size=700x559
2026-12-03 19:34:31 UTC  CROP  P16 P16_c02.jpg scan_box=1424,1279,1591,1379 size=700x419
2026-12-03 19:34:31 UTC  CROP  P24 P24_c02.jpg scan_box=697,1974,846,2047 size=700x343
2026-12-03 19:34:58 UTC  READINGS  places=22 letters=40 seen_sha256=aaf5e96a36c1e12ee000aa598110fccc98d6317a812c06bc74a363f8c03f984f
2026-12-03 19:36:44 UTC  APPLY  places=22 changed=16 page_sha256=bb190dfe1d6e2ed192db752095739151af1414d4f7ebd7d2a3c6a4b97c9e493f answers_sha256=675d1d275ed3daa974ce42a21c5ac648fb338d54635a0f0d11ff164999a5c988 unknown_commands=0
2026-12-03 19:36:44 UTC  DONE  all conditions hold
2026-12-03 19:49:23 UTC  DONE  all conditions hold
```
