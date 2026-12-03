# How the run worked: Q156x7_21_156-7_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_21_156-7_113

Page: cote 156-7, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:15:35 UTC  PLACES  places=22 pictures=5 his=1 placed_by_map=22
2026-12-03 12:16:36 UTC  CROP  P01 P01_c01.jpg scan_box=330,367,756,531 size=700x269
2026-12-03 12:16:36 UTC  CROP  P01 P01_c02.jpg scan_box=560,69,1170,164 size=700x109
2026-12-03 12:16:36 UTC  CROP  P02 P02_c01.jpg scan_box=502,487,688,595 size=700x406
2026-12-03 12:16:36 UTC  CROP  P03 P03_c01.jpg scan_box=736,507,1019,602 size=700x235
2026-12-03 12:16:36 UTC  CROP  P04 P04_c01.jpg scan_box=504,610,635,700 size=700x481
2026-12-03 12:16:37 UTC  CROP  P05 P05_c01.jpg scan_box=369,722,893,912 size=700x254 on=G02
2026-12-03 12:16:37 UTC  CROP  P05 P05_c02.jpg scan_box=821,792,1194,923 size=700x246 on=G02
2026-12-03 12:16:37 UTC  CROP  P06 P06_c01.jpg scan_box=364,915,866,1002 size=700x121 on=G03
2026-12-03 12:16:37 UTC  CROP  P07 P07_c01.jpg scan_box=409,960,877,1041 size=700x121 on=G03
2026-12-03 12:16:37 UTC  CROP  P08 P08_c01.jpg scan_box=249,1037,448,1188 size=700x531 on=G03
2026-12-03 12:16:37 UTC  CROP  P11 P11_c01.jpg scan_box=1352,1189,1592,1266 size=700x225
2026-12-03 12:16:38 UTC  CROP  P12 P12_c01.jpg scan_box=939,1442,1454,1574 size=700x179
2026-12-03 12:16:38 UTC  CROP  P13 P13_c01.jpg scan_box=679,1618,1002,1719 size=700x219
2026-12-03 12:16:38 UTC  CROP  P14 P14_c01.jpg scan_box=646,1801,928,1908 size=700x266
2026-12-03 12:16:39 UTC  CROP  P15 P15_c01.jpg scan_box=751,1886,1159,1987 size=700x173
2026-12-03 12:16:39 UTC  CROP  P16 P16_c01.jpg scan_box=1127,1888,1420,1999 size=700x265
2026-12-03 12:16:39 UTC  CROP  P17 P17_c01.jpg scan_box=1154,1969,1242,2050 size=700x644
2026-12-03 12:16:39 UTC  CROP  P18 P18_c01.jpg scan_box=1410,1937,1590,2029 size=700x358
2026-12-03 12:16:39 UTC  CROP  P19 P19_c01.jpg scan_box=663,2085,962,2227 size=700x332
2026-12-03 12:16:39 UTC  CROP  P20 P20_c01.jpg scan_box=1117,2055,1323,2163 size=700x367
2026-12-03 12:16:40 UTC  CROP  P21 P21_c01.jpg scan_box=1369,2145,1455,2235 size=669x700
2026-12-03 12:16:40 UTC  CROP  P22 P22_c01.jpg scan_box=1459,2127,1615,2241 size=700x512
2026-12-03 12:16:40 UTC  CROP  P23 P23_c01.jpg scan_box=74,29,322,390 size=481x700 on=G01
2026-12-03 12:16:40 UTC  CROP  P24 P24_c01.jpg scan_box=126,628,338,889 size=569x700 on=G02
2026-12-03 12:18:31 UTC  READINGS  places=22 letters=44 seen_sha256=dabac096bfdbfbae790be6675139b749cacf6ee36de9bb2aaa14fdb923ec8700
2026-12-03 12:20:30 UTC  CROP  X01 X01_c01.jpg scan_box=803,621,964,708 size=700x378 on=G02
2026-12-03 12:22:01 UTC  APPLY  places=22 changed=8 page_sha256=41fbb9bf7807549dca14e00535354c82ef792e715bd0d292604d0f8af5f4c956 answers_sha256=ff78c743aec18d0984952599ce00887c7fef1809a57ed694ab176f05b0fb4229 unknown_commands=0
2026-12-03 12:22:01 UTC  DONE  all conditions hold
2026-12-03 12:29:03 UTC  DONE  all conditions hold
```
