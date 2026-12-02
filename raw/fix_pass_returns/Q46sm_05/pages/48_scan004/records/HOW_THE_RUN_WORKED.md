# How the run worked: Q46sm_05_48_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46sm_05_48_004

Page: cote 48, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 8 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 8 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:38 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=23
2026-12-02 15:47:59 UTC  CROP  P01 P01_c01.jpg scan_box=916,108,1014,198 size=700x643
2026-12-02 15:47:59 UTC  CROP  P03 P03_c01.jpg scan_box=546,376,721,485 size=700x436
2026-12-02 15:48:00 UTC  CROP  P10 P10_c01.jpg scan_box=1023,1284,1172,1346 size=700x291
2026-12-02 15:48:00 UTC  CROP  P15 P15_c01.jpg scan_box=652,1598,740,1674 size=700x605
2026-12-02 15:48:00 UTC  CROP  P17 P17_c01.jpg scan_box=938,1653,1027,1713 size=700x472
2026-12-02 15:48:00 UTC  CROP  P18 P18_c01.jpg scan_box=1011,1660,1078,1713 size=700x554
2026-12-02 15:48:00 UTC  CROP  P21 P21_c01.jpg scan_box=1547,1807,1624,1869 size=700x564
2026-12-02 15:48:00 UTC  CROP  P22 P22_c01.jpg scan_box=611,1857,684,1976 size=429x700
2026-12-02 15:48:01 UTC  CROP  P23 P23_c01.jpg scan_box=1306,1856,1484,1963 size=700x421
2026-12-02 15:48:01 UTC  CROP  X01 X01_c01.jpg scan_box=1161,914,1240,992 size=700x691 on=G02
2026-12-02 15:48:01 UTC  CROP  P27 P27_c01.jpg scan_box=178,549,292,690 size=566x700
2026-12-02 15:48:01 UTC  CROP  P29 P29_c01.jpg scan_box=15,1322,398,1512 size=700x347
2026-12-02 15:49:53 UTC  READINGS  places=18 letters=25 seen_sha256=5bcee827b4cb9e3ef548a4b0f795e8b1133b4ed24e33248b18ed2d722550f3f3
2026-12-02 15:51:29 UTC  CROP  P03 P03_c02.jpg scan_box=1179,383,1227,441 size=579x700
2026-12-02 15:51:29 UTC  CROP  P36 P36_c01.jpg scan_box=106,102,333,216 size=700x352
2026-12-02 15:51:29 UTC  CROP  P37 P37_c01.jpg scan_box=106,200,201,318 size=564x700
2026-12-02 15:51:29 UTC  CROP  P38 P38_c01.jpg scan_box=117,356,356,489 size=700x390
2026-12-02 15:51:29 UTC  CROP  P40 P40_c01.jpg scan_box=87,1591,269,1698 size=700x412
2026-12-02 15:51:30 UTC  CROP  P41 P41_c01.jpg scan_box=155,1727,258,1826 size=700x673
2026-12-02 15:51:30 UTC  CROP  P42 P42_c01.jpg scan_box=204,1811,288,1898 size=676x700
2026-12-02 15:51:30 UTC  CROP  X02 X02_c01.jpg scan_box=772,1215,866,1272 size=700x424 on=G03
2026-12-02 15:53:17 UTC  APPLY  places=18 changed=2 page_sha256=19faa1fca3152748938ccaedb2b79b1f7bd1928e111059f099597dab1782edaa answers_sha256=3f52fbe1063a5e54fef1aa5cc4583c6e561db9f894eed5e65946fde181ef72a3 unknown_commands=0
2026-12-02 15:53:17 UTC  DONE  all conditions hold
```
