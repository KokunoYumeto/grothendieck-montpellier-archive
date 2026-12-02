# How the run worked: Q134x2_16_134-2_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_16_134-2_053

Page: cote 134-2, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 6 |
| PAGE | 5 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:26 UTC  PLACES  places=29 pictures=6 his=2 placed_by_map=32
2026-12-02 12:43:18 UTC  CROP  P01 P01_c01.jpg scan_box=524,101,595,172 size=700x700
2026-12-02 12:43:18 UTC  CROP  P02 P02_c01.jpg scan_box=1001,175,1071,252 size=636x700
2026-12-02 12:43:18 UTC  CROP  P03 P03_c01.jpg scan_box=1059,170,1133,225 size=700x520
2026-12-02 12:43:18 UTC  CROP  P04 P04_c01.jpg scan_box=1304,173,1378,247 size=700x700
2026-12-02 12:43:19 UTC  CROP  P07 P07_c01.jpg scan_box=561,523,615,574 size=700x661
2026-12-02 12:43:19 UTC  CROP  P08 P08_c01.jpg scan_box=1004,525,1051,576 size=645x700
2026-12-02 12:43:19 UTC  CROP  P09 P09_c01.jpg scan_box=585,583,696,665 size=700x517
2026-12-02 12:43:19 UTC  CROP  P09 P09_c02.jpg scan_box=740,592,832,662 size=700x533
2026-12-02 12:43:19 UTC  CROP  P09 P09_c03.jpg scan_box=1026,585,1246,675 size=700x286
2026-12-02 12:43:20 UTC  CROP  P10 P10_c01.jpg scan_box=857,861,1039,941 size=700x308
2026-12-02 12:43:20 UTC  CROP  P10 P10_c02.jpg scan_box=1030,863,1215,939 size=700x288
2026-12-02 12:43:20 UTC  CROP  P11 P11_c01.jpg scan_box=1005,959,1071,1014 size=700x583
2026-12-02 12:43:20 UTC  CROP  P12 P12_c01.jpg scan_box=859,1016,987,1082 size=700x361
2026-12-02 12:43:20 UTC  CROP  P13 P13_c01.jpg scan_box=568,1087,776,1176 size=700x300
2026-12-02 12:43:20 UTC  CROP  P13 P13_c02.jpg scan_box=783,1090,1021,1175 size=700x250
2026-12-02 12:44:10 UTC  CROP  P14 P14_c01.jpg scan_box=309,1302,391,1371 size=700x589
2026-12-02 12:44:10 UTC  CROP  P15 P15_c01.jpg scan_box=603,1306,643,1367 size=459x700
2026-12-02 12:44:10 UTC  CROP  P16 P16_c01.jpg scan_box=674,1307,723,1366 size=581x700
2026-12-02 12:44:11 UTC  CROP  P17 P17_c01.jpg scan_box=806,1307,886,1371 size=700x560
2026-12-02 12:44:11 UTC  CROP  P18 P18_c01.jpg scan_box=855,1447,915,1515 size=618x700
2026-12-02 12:44:11 UTC  CROP  P19 P19_c01.jpg scan_box=1242,1459,1287,1516 size=553x700
2026-12-02 12:44:11 UTC  CROP  P20 P20_c01.jpg scan_box=1310,1460,1354,1518 size=531x700
2026-12-02 12:44:12 UTC  CROP  P21 P21_c01.jpg scan_box=1053,1521,1112,1584 size=656x700
2026-12-02 12:44:12 UTC  CROP  P23 P23_c01.jpg scan_box=226,1724,361,1786 size=700x321
2026-12-02 12:44:12 UTC  CROP  P24 P24_c01.jpg scan_box=352,1736,456,1782 size=700x310
2026-12-02 12:44:12 UTC  CROP  P25 P25_c01.jpg scan_box=222,1789,295,1865 size=672x700
2026-12-02 12:44:12 UTC  CROP  P26 P26_c01.jpg scan_box=742,1787,799,1862 size=532x700
2026-12-02 12:44:13 UTC  CROP  P27 P27_c01.jpg scan_box=1362,1788,1417,1856 size=566x700
2026-12-02 12:44:13 UTC  CROP  P28 P28_c01.jpg scan_box=329,1857,370,1922 size=442x700
2026-12-02 12:44:13 UTC  CROP  P29 P29_c01.jpg scan_box=367,1867,408,1921 size=531x700
2026-12-02 12:44:13 UTC  CROP  P30 P30_c01.jpg scan_box=820,1934,983,2007 size=700x313
2026-12-02 12:44:14 UTC  CROP  P30 P30_c02.jpg scan_box=984,1919,1170,2006 size=700x327
2026-12-02 12:44:14 UTC  CROP  P31 P31_c01.jpg scan_box=491,2052,579,2122 size=700x557
2026-12-02 12:44:14 UTC  CROP  P31 P31_c02.jpg scan_box=797,2057,1044,2139 size=700x232
2026-12-02 12:44:14 UTC  CROP  P32 P32_c01.jpg scan_box=291,2149,350,2211 size=666x700
2026-12-02 12:45:47 UTC  READINGS  places=29 letters=58 seen_sha256=fd44386b3c4f3633b8c7519dcfedfa884539511e60683ce2ad23a58f923e9129
2026-12-02 12:50:46 UTC  CROP  X01 X01_c01.jpg scan_box=903,389,983,448 size=700x516 on=G02
2026-12-02 12:50:46 UTC  CROP  X02 X02_c01.jpg scan_box=672,1015,798,1084 size=700x383 on=G03
2026-12-02 12:52:53 UTC  APPLY  places=29 changed=9 page_sha256=05ba3ccf42b4e15630674700a19ca962a94ec017925fd13f27f22d321bbb26b9 answers_sha256=9edbe3e014f7375c82f03bc71e45bf641113116d7d8969d65ea91bdf84078fac unknown_commands=0
2026-12-02 12:52:53 UTC  DONE  all conditions hold
2026-12-02 12:59:12 UTC  DONE  all conditions hold
```
