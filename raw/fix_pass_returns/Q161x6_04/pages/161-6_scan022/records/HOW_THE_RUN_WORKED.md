# How the run worked: Q161x6_04_161-6_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_04_161-6_022

Page: cote 161-6, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 08:42:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:27:34 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=23
2026-12-03 08:29:28 UTC  CROP  P01 P01_c01.jpg scan_box=207,96,308,326 size=307x700 on=G01
2026-12-03 08:29:28 UTC  CROP  P01 P01_c02.jpg scan_box=311,119,617,351 size=700x531 on=G01
2026-12-03 08:29:29 UTC  CROP  P04 P04_c01.jpg scan_box=987,522,1163,582 size=700x239 on=G01
2026-12-03 08:29:29 UTC  CROP  P05 P05_c01.jpg scan_box=1391,533,1479,588 size=700x438 on=G01
2026-12-03 08:29:29 UTC  CROP  P06 P06_c01.jpg scan_box=1441,494,1701,609 size=700x310 on=page.jpg
2026-12-03 08:29:29 UTC  CROP  P07 P07_c01.jpg scan_box=832,566,1025,644 size=700x283 on=G01
2026-12-03 08:29:29 UTC  CROP  P08 P08_c01.jpg scan_box=1276,643,1518,714 size=700x205 on=G02
2026-12-03 08:29:29 UTC  CROP  P09 P09_c01.jpg scan_box=1146,708,1330,768 size=700x228 on=G02
2026-12-03 08:29:29 UTC  CROP  P10 P10_c01.jpg scan_box=934,769,1417,822 size=700x77 on=G02
2026-12-03 08:29:30 UTC  CROP  P11 P11_c01.jpg scan_box=119,639,322,856 size=655x700 on=page.jpg
2026-12-03 08:29:30 UTC  CROP  P12 P12_c01.jpg scan_box=211,873,591,1421 size=485x700 on=page.jpg
2026-12-03 08:29:30 UTC  CROP  P13 P13_c01.jpg scan_box=1221,999,1583,1125 size=700x244 on=G03
2026-12-03 08:29:30 UTC  CROP  P13 P13_c02.jpg scan_box=792,1104,954,1234 size=700x562 on=G03
2026-12-03 08:29:30 UTC  CROP  P14 P14_c01.jpg scan_box=1223,1236,1456,1449 size=700x640 on=G04
2026-12-03 08:29:30 UTC  CROP  P15 P15_c01.jpg scan_box=500,1454,948,1604 size=700x234 on=G04
2026-12-03 08:29:31 UTC  CROP  P16 P16_c01.jpg scan_box=695,1660,1154,1750 size=700x137 on=G05
2026-12-03 08:29:31 UTC  CROP  P17 P17_c01.jpg scan_box=644,1825,1202,1921 size=700x120 on=G05
2026-12-03 08:29:31 UTC  CROP  P18 P18_c01.jpg scan_box=757,1957,1224,2106 size=700x223 on=G06
2026-12-03 08:29:31 UTC  CROP  P19 P19_c01.jpg scan_box=490,2011,686,2080 size=700x246 on=G06
2026-12-03 08:29:31 UTC  CROP  P20 P20_c01.jpg scan_box=266,2087,488,2155 size=700x214 on=G06
2026-12-03 08:29:31 UTC  CROP  P21 P21_c01.jpg scan_box=32,2105,248,2218 size=700x366 on=G06
2026-12-03 08:29:31 UTC  CROP  P22 P22_c01.jpg scan_box=444,2230,900,2320 size=700x138 on=G06
2026-12-03 08:31:56 UTC  READINGS  places=22 letters=44 seen_sha256=fae2f31e3c2c7bf6bb4170cd1588a2f57c3f813d54887059ede0555f90d5a087
2026-12-03 08:39:41 UTC  CROP  P16 P16_c02.jpg scan_box=394,1634,547,1774 size=700x641 on=G05
2026-12-03 08:39:41 UTC  CROP  P13 P13_c03.jpg scan_box=1547,1119,1682,1235 size=700x601 on=G03
2026-12-03 08:39:41 UTC  CROP  P22 P22_c02.jpg scan_box=323,2235,916,2301 size=700x78 on=G06
2026-12-03 08:42:00 UTC  APPLY  places=22 changed=10 page_sha256=13d94b33a8fb0e003d8ea1293070eca5036988b0a74776aa64e63f28e9f132f7 answers_sha256=ce2b41cf407e0dca232ce55b3b541b050658f47c2f393df58fd336dd4cf3a3f2 unknown_commands=0
2026-12-03 08:42:00 UTC  DONE  all conditions hold
```
