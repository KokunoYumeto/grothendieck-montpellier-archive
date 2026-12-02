# How the run worked: Q125_01_125_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q125_01_125_004

Page: cote 125, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 32 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| PLAIN | 15 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 32 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 17 |
| kept, without a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:27 UTC  PLACES  places=38 pictures=6 his=0 placed_by_map=50
2026-12-02 11:40:33 UTC  CROP  P02 P02_c01.jpg scan_box=674,178,765,237 size=700x454
2026-12-02 11:40:33 UTC  CROP  P03 P03_c01.jpg scan_box=1009,171,1179,258 size=700x358
2026-12-02 11:40:33 UTC  CROP  P06 P06_c01.jpg scan_box=691,318,817,369 size=700x283
2026-12-02 11:40:33 UTC  CROP  P11 P11_c01.jpg scan_box=269,448,499,511 size=700x192
2026-12-02 11:40:34 UTC  CROP  P15 P15_c01.jpg scan_box=1364,584,1447,648 size=700x540
2026-12-02 11:40:34 UTC  CROP  P22 P22_c01.jpg scan_box=867,915,1061,1011 size=700x346
2026-12-02 11:40:34 UTC  CROP  P23 P23_c01.jpg scan_box=1186,909,1614,1011 size=700x167
2026-12-02 11:40:34 UTC  CROP  P32 P32_c01.jpg scan_box=945,1189,1080,1266 size=700x399
2026-12-02 11:40:34 UTC  CROP  P40 P40_c01.jpg scan_box=1368,1391,1520,1450 size=700x272
2026-12-02 11:40:35 UTC  CROP  P42 P42_c01.jpg scan_box=481,1509,749,1607 size=700x256
2026-12-02 11:40:35 UTC  CROP  P43 P43_c01.jpg scan_box=747,1522,913,1589 size=700x283
2026-12-02 11:40:35 UTC  CROP  P45 P45_c01.jpg scan_box=12,1585,261,1829 size=700x686
2026-12-02 11:40:35 UTC  CROP  P46 P46_c01.jpg scan_box=1484,1600,1681,1656 size=700x199
2026-12-02 11:40:35 UTC  CROP  P48 P48_c01.jpg scan_box=1138,1815,1707,1902 size=700x107 on=page.jpg
2026-12-02 11:40:35 UTC  CROP  P50 P50_c01.jpg scan_box=1591,2011,1715,2077 size=700x373
2026-12-02 11:40:36 UTC  CROP  P53 P53_c01.jpg scan_box=43,781,243,998 size=645x700
2026-12-02 11:40:36 UTC  CROP  P54 P54_c01.jpg scan_box=70,1355,255,1521 size=700x628
2026-12-02 11:40:36 UTC  CROP  P55 P55_c01.jpg scan_box=19,1567,263,1870 size=564x700
2026-12-02 11:40:36 UTC  CROP  P56 P56_c01.jpg scan_box=15,2137,90,2216 size=665x700
2026-12-02 11:42:31 UTC  READINGS  places=38 letters=74 seen_sha256=0b957378fde305693f1b01ee298dc79c4ff8b38a97c40d7e346ae13b58db6852
2026-12-02 11:44:51 UTC  CROP  P53 P53_c02.jpg scan_box=47,789,396,1002 size=700x427 on=page.jpg
2026-12-02 11:44:51 UTC  CROP  P46 P46_c02.jpg scan_box=656,1795,841,1866 size=700x269 on=G05
2026-12-02 11:44:51 UTC  CROP  X01 X01_c01.jpg scan_box=1447,121,1700,172 size=700x141 on=G01
2026-12-02 11:44:51 UTC  CROP  X02 X02_c01.jpg scan_box=588,1324,1204,1403 size=700x90 on=G04
2026-12-02 11:44:51 UTC  CROP  X03 X03_c01.jpg scan_box=810,1922,1121,2004 size=700x185 on=G06
2026-12-02 11:44:51 UTC  CROP  P48 P48_c02.jpg scan_box=1605,1799,1723,1898 size=700x587 on=page.jpg
2026-12-02 11:46:47 UTC  CROP  P46 P46_c03.jpg scan_box=937,1801,1084,1857 size=700x267 on=G05
2026-12-02 11:46:47 UTC  CROP  X03 X03_c02.jpg scan_box=297,1395,869,1502 size=700x131 on=G04
2026-12-02 11:46:48 UTC  CROP  X04 X04_c01.jpg scan_box=1508,1307,1708,1402 size=700x332 on=G04
2026-12-02 11:50:50 UTC  APPLY  places=38 changed=4 page_sha256=1c42c3ab5f360f701fa10c0f73bcbb02bb0881a89ab2d399759f6b2e98420081 answers_sha256=6ab01e5001d2298a782b995d2f446441fdad2dda03998485375c09756641380e unknown_commands=0
2026-12-02 11:50:51 UTC  DONE  all conditions hold
2026-12-02 12:13:16 UTC  APPLY  places=38 changed=4 page_sha256=1c42c3ab5f360f701fa10c0f73bcbb02bb0881a89ab2d399759f6b2e98420081 answers_sha256=340af8912bf52b639056f7add00b689175f71c8bd0d8f85bf2fa9a3d0476dd45 unknown_commands=0
2026-12-02 12:13:16 UTC  DONE  all conditions hold
2026-12-02 12:17:40 UTC  DONE  all conditions hold
```
