# How the run worked: FIXA117_69_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA117_69_023

Page: cote 69, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:45:14 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=0
2026-12-01 10:46:36 UTC  CROP  P01 P01_c01.jpg scan_box=231,64,433,140 size=700x263
2026-12-01 10:46:39 UTC  CROP  P02 P02_c01.jpg scan_box=288,307,529,389 size=700x238
2026-12-01 10:46:42 UTC  CROP  P03 P03_c01.jpg scan_box=731,310,928,384 size=700x263
2026-12-01 10:46:44 UTC  CROP  P04 P04_c01.jpg scan_box=231,477,398,576 size=700x415
2026-12-01 10:46:45 UTC  CROP  P05 P05_c01.jpg scan_box=433,492,612,543 size=700x199
2026-12-01 10:46:46 UTC  CROP  P06 P06_c01.jpg scan_box=1163,438,1600,518 size=700x128
2026-12-01 10:46:47 UTC  CROP  P07 P07_c01.jpg scan_box=252,597,534,658 size=700x151
2026-12-01 10:46:48 UTC  CROP  P08 P08_c01.jpg scan_box=608,539,762,636 size=700x441
2026-12-01 10:46:50 UTC  CROP  P09 P09_c01.jpg scan_box=1329,534,1618,595 size=700x148
2026-12-01 10:46:51 UTC  CROP  P10 P10_c01.jpg scan_box=1279,638,1628,752 size=700x229
2026-12-01 10:46:52 UTC  CROP  P11 P11_c01.jpg scan_box=464,867,638,941 size=700x298
2026-12-01 10:46:53 UTC  CROP  P13 P13_c01.jpg scan_box=471,933,670,1033 size=700x352
2026-12-01 10:46:54 UTC  CROP  P14 P14_c01.jpg scan_box=1218,939,1350,1028 size=700x472
2026-12-01 10:46:56 UTC  CROP  P17 P17_c01.jpg scan_box=1266,1040,1420,1105 size=700x295
2026-12-01 10:46:58 UTC  CROP  P18 P18_c01.jpg scan_box=1419,1053,1486,1099 size=700x481
2026-12-01 10:46:59 UTC  CROP  P19 P19_c01.jpg scan_box=311,1169,720,1257 size=700x151
2026-12-01 10:47:26 UTC  CROP  P04 P04_c02.jpg scan_box=200,424,433,545 size=700x364 on=page.jpg
2026-12-01 10:47:27 UTC  CROP  P06 P06_c02.jpg scan_box=1262,444,1483,541 size=700x307 on=page.jpg
2026-12-01 10:47:27 UTC  CROP  P12 P12_c01.jpg scan_box=1291,866,1500,920 size=700x181
2026-12-01 10:47:28 UTC  CROP  P15 P15_c01.jpg scan_box=1424,933,1621,1007 size=700x263
2026-12-01 10:47:28 UTC  CROP  P16 P16_c01.jpg scan_box=793,1011,919,1097 size=700x478
2026-12-01 10:47:28 UTC  CROP  P19 P19_c02.jpg scan_box=380,1138,830,1295 size=700x244 on=page.jpg
2026-12-01 10:47:55 UTC  READINGS  places=19 letters=30 seen_sha256=f8c7849b8ac4ad6e29cd852085123cf7c7b90d61068afa71574cff46d2783fd0
2026-12-01 10:48:22 UTC  CROP  P03 P03_c02.jpg scan_box=863,306,934,387 size=614x700
2026-12-01 10:48:22 UTC  CROP  P05 P05_c02.jpg scan_box=438,479,599,543 size=700x278 on=G02
2026-12-01 10:48:23 UTC  CROP  P09 P09_c02.jpg scan_box=200,654,508,747 size=700x211
2026-12-01 10:48:23 UTC  CROP  P19 P19_c03.jpg scan_box=304,1146,826,1287 size=700x189 on=page.jpg
2026-12-01 10:49:03 UTC  APPLY  places=19 changed=4 page_sha256=8b1bef6ca365e0ab263d07afbca42537f2fd7057b441aad9456cba3e870fe703 answers_sha256=7b22fb105312a1fb3b224fa47d411dde2e98f01d2c1fee9549ad4f0733bd9705 unknown_commands=0
2026-12-01 10:49:19 UTC  DONE  all conditions hold
2026-12-01 15:44:44 UTC  DONE  all conditions hold
```
