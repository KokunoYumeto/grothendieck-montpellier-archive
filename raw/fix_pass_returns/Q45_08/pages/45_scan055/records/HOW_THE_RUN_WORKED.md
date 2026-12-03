# How the run worked: Q45_08_45_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_08_45_055

Page: cote 45, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 20:51:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 6 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 20 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:45:12 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=32
2026-12-03 20:45:33 UTC  CROP  P01 P01_c01.jpg scan_box=859,96,1175,187 size=700x202
2026-12-03 20:45:33 UTC  CROP  P02 P02_c01.jpg scan_box=1248,95,1465,190 size=700x306
2026-12-03 20:45:33 UTC  CROP  P04 P04_c01.jpg scan_box=439,182,617,247 size=700x256
2026-12-03 20:45:33 UTC  CROP  P05 P05_c01.jpg scan_box=1332,262,1541,358 size=700x322
2026-12-03 20:45:33 UTC  CROP  P06 P06_c01.jpg scan_box=958,479,1181,577 size=700x308
2026-12-03 20:45:33 UTC  CROP  P07 P07_c01.jpg scan_box=1139,484,1467,580 size=700x205
2026-12-03 20:45:33 UTC  CROP  P08 P08_c01.jpg scan_box=419,575,818,682 size=700x188
2026-12-03 20:45:33 UTC  CROP  P09 P09_c01.jpg scan_box=1206,590,1431,672 size=700x255
2026-12-03 20:45:33 UTC  CROP  P11 P11_c01.jpg scan_box=1309,647,1629,795 size=700x324
2026-12-03 20:45:34 UTC  CROP  P11 P11_c02.jpg scan_box=456,749,1031,837 size=700x107
2026-12-03 20:45:34 UTC  CROP  P12 P12_c01.jpg scan_box=461,779,755,886 size=700x255
2026-12-03 20:45:34 UTC  CROP  P13 P13_c01.jpg scan_box=814,838,996,917 size=700x304
2026-12-03 20:45:46 UTC  CROP  P14 P14_c01.jpg scan_box=335,909,534,992 size=700x292
2026-12-03 20:45:46 UTC  CROP  P15 P15_c01.jpg scan_box=855,902,1068,1001 size=700x325
2026-12-03 20:45:46 UTC  CROP  P16 P16_c01.jpg scan_box=325,992,808,1093 size=700x146
2026-12-03 20:45:47 UTC  CROP  P16 P16_c02.jpg scan_box=781,996,1268,1096 size=700x144
2026-12-03 20:45:47 UTC  CROP  P17 P17_c01.jpg scan_box=1285,1001,1592,1085 size=700x192
2026-12-03 20:45:47 UTC  CROP  P18 P18_c01.jpg scan_box=946,1080,1365,1172 size=700x154
2026-12-03 20:45:47 UTC  CROP  P20 P20_c01.jpg scan_box=777,1194,906,1278 size=700x456
2026-12-03 20:45:47 UTC  CROP  P21 P21_c01.jpg scan_box=316,1300,484,1389 size=700x371
2026-12-03 20:45:47 UTC  CROP  P22 P22_c01.jpg scan_box=1081,1294,1264,1388 size=700x360
2026-12-03 20:45:47 UTC  CROP  P23 P23_c01.jpg scan_box=1275,1281,1433,1380 size=700x439
2026-12-03 20:45:47 UTC  CROP  P24 P24_c01.jpg scan_box=284,1368,544,1460 size=700x248
2026-12-03 20:45:47 UTC  CROP  P25 P25_c01.jpg scan_box=690,1388,862,1460 size=700x293
2026-12-03 20:45:58 UTC  CROP  P26 P26_c01.jpg scan_box=333,1486,472,1560 size=700x373
2026-12-03 20:45:58 UTC  CROP  P27 P27_c01.jpg scan_box=850,1536,1518,1649 size=700x118
2026-12-03 20:45:58 UTC  CROP  P28 P28_c01.jpg scan_box=764,1691,980,1793 size=700x331
2026-12-03 20:45:58 UTC  CROP  P30 P30_c01.jpg scan_box=1085,1661,1283,1763 size=700x361
2026-12-03 20:45:58 UTC  CROP  P32 P32_c01.jpg scan_box=706,1758,915,1871 size=700x378
2026-12-03 20:45:59 UTC  CROP  P33 P33_c01.jpg scan_box=16,633,393,902 size=700x499
2026-12-03 20:45:59 UTC  CROP  P33 P33_c02.jpg scan_box=16,752,455,1097 size=700x550
2026-12-03 20:45:59 UTC  CROP  P34 P34_c01.jpg scan_box=11,1081,336,1345 size=700x569 on=page.jpg
2026-12-03 20:46:22 UTC  READINGS  places=29 letters=58 seen_sha256=b0d9061f3dfcb9b1588440dcac278b0cdcee78114ec059c0391b1539403f5e89
2026-12-03 20:46:38 UTC  CROP  X01 X01_c01.jpg scan_box=1092,1665,1273,1763 size=700x379 on=G04
2026-12-03 20:46:38 UTC  CROP  X02 X02_c01.jpg scan_box=1065,251,1317,363 size=700x311 on=G01
2026-12-03 20:46:38 UTC  CROP  X03 X03_c01.jpg scan_box=571,1379,771,1469 size=700x315 on=G03
2026-12-03 20:47:29 UTC  APPLY  places=29 changed=10 page_sha256=57fce2755314139064154264d8b1b61cf25a8cfe45b4bd444f4b74edfd721b44 answers_sha256=91a8951d2a5eb0a9f39327a9e5f621e74093d9718dd676da0094e375eca942fc unknown_commands=0
2026-12-03 20:47:29 UTC  DONE  all conditions hold
2026-12-03 20:51:50 UTC  DONE  all conditions hold
```
