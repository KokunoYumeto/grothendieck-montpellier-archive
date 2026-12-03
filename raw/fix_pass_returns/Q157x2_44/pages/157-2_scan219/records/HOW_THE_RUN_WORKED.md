# How the run worked: Q157x2_44_157-2_219

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_44_157-2_219

Page: cote 157-2, scan 219. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:21 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=33
2026-12-03 15:37:38 UTC  CROP  P02 P02_c01.jpg scan_box=493,241,616,308 size=700x381
2026-12-03 15:37:39 UTC  CROP  P04 P04_c01.jpg scan_box=1471,292,1615,363 size=700x345
2026-12-03 15:37:39 UTC  CROP  P06 P06_c01.jpg scan_box=884,353,1196,458 size=700x236
2026-12-03 15:37:40 UTC  CROP  P09 P09_c01.jpg scan_box=1153,575,1375,653 size=700x246
2026-12-03 15:37:40 UTC  CROP  P10 P10_c01.jpg scan_box=247,664,412,747 size=700x352 on=G01
2026-12-03 15:37:40 UTC  CROP  P13 P13_c01.jpg scan_box=692,824,888,920 size=700x343
2026-12-03 15:37:41 UTC  CROP  P17 P17_c01.jpg scan_box=894,1221,1380,1320 size=700x143
2026-12-03 15:37:41 UTC  CROP  P17 P17_c02.jpg scan_box=357,1293,1320,1382 size=700x65
2026-12-03 15:37:41 UTC  CROP  P18 P18_c01.jpg scan_box=1368,1314,1457,1379 size=700x511
2026-12-03 15:37:42 UTC  CROP  P19 P19_c01.jpg scan_box=274,1369,888,1469 size=700x114
2026-12-03 15:37:42 UTC  CROP  P20 P20_c01.jpg scan_box=838,1348,1290,1446 size=700x152
2026-12-03 15:37:43 UTC  CROP  P21 P21_c01.jpg scan_box=506,1468,764,1542 size=700x201
2026-12-03 15:37:43 UTC  CROP  P22 P22_c01.jpg scan_box=1313,1507,1617,1584 size=700x177 on=G04
2026-12-03 15:37:43 UTC  CROP  P25 P25_c01.jpg scan_box=526,1705,1065,1835 size=700x169
2026-12-03 15:37:44 UTC  CROP  P25 P25_c02.jpg scan_box=1055,1686,1650,1806 size=700x141
2026-12-03 15:37:44 UTC  CROP  P27 P27_c01.jpg scan_box=760,1830,972,1904 size=700x244
2026-12-03 15:37:44 UTC  CROP  P32 P32_c01.jpg scan_box=855,2082,962,2143 size=700x399 on=G05
2026-12-03 15:37:44 UTC  CROP  P33 P33_c01.jpg scan_box=547,2171,990,2289 size=700x186
2026-12-03 15:37:45 UTC  CROP  P33 P33_c02.jpg scan_box=1139,2129,1661,2263 size=700x180
2026-12-03 15:38:39 UTC  CROP  P18 P18_c02.jpg scan_box=1304,1311,1383,1379 size=700x603
2026-12-03 15:39:17 UTC  READINGS  places=16 letters=16 seen_sha256=496e0655ec10e840189ac9159fea13eedd6dbdeea91bfb9f4e13a0d55ffda01c
2026-12-03 15:41:39 UTC  CROP  X01 X01_c01.jpg scan_box=914,352,1266,472 size=700x239 on=G01
2026-12-03 15:41:39 UTC  CROP  X02 X02_c01.jpg scan_box=1337,570,1549,655 size=700x281 on=G01
2026-12-03 15:42:46 UTC  APPLY  places=16 changed=12 page_sha256=3b85fcbd2b5a80b9406b4b77b5cc38ab2310cac2ead204cf64174064747a6f87 answers_sha256=49c3d4309704f1a12c2e210f4b77fbde58d678ef7c3e637fecb8858fd91627eb unknown_commands=0
2026-12-03 15:42:46 UTC  DONE  all conditions hold
2026-12-03 15:58:55 UTC  DONE  all conditions hold
```
