# How the run worked: FIXA77_77_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA77_77_025

Page: cote 77, scan 25. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:59:44 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=18
2026-12-01 11:01:20 UTC  CROP  P01 P01_c01.jpg scan_box=560,95,743,157 size=700x237
2026-12-01 11:01:28 UTC  CROP  P01 P01_c02.jpg scan_box=769,94,957,155 size=700x227
2026-12-01 11:01:37 UTC  CROP  P02 P02_c01.jpg scan_box=447,213,1131,313 size=700x102
2026-12-01 11:01:45 UTC  CROP  P02 P02_c02.jpg scan_box=1020,287,1534,386 size=700x135
2026-12-01 11:01:55 UTC  CROP  P02 P02_c03.jpg scan_box=757,388,1174,485 size=700x163
2026-12-01 11:01:59 UTC  CROP  P02 P02_c04.jpg scan_box=1002,406,1546,500 size=700x121
2026-12-01 11:02:09 UTC  CROP  P03 P03_c01.jpg scan_box=1189,477,1671,719 size=700x351
2026-12-01 11:02:17 UTC  CROP  P04 P04_c01.jpg scan_box=411,580,850,721 size=700x225
2026-12-01 11:02:30 UTC  CROP  P05 P05_c01.jpg scan_box=481,836,881,934 size=700x172
2026-12-01 11:02:36 UTC  CROP  P05 P05_c02.jpg scan_box=1099,829,1306,922 size=700x314
2026-12-01 11:02:46 UTC  CROP  P06 P06_c01.jpg scan_box=354,967,680,1067 size=700x215
2026-12-01 11:02:52 UTC  CROP  P06 P06_c02.jpg scan_box=699,1046,1001,1126 size=700x185
2026-12-01 11:04:48 UTC  CROP  P07 P07_c01.jpg scan_box=193,1315,628,1400 size=700x137
2026-12-01 11:04:48 UTC  CROP  P08 P08_c01.jpg scan_box=211,1422,441,1502 size=700x243
2026-12-01 11:04:48 UTC  CROP  P09 P09_c01.jpg scan_box=775,1469,1225,1594 size=700x194
2026-12-01 11:04:48 UTC  CROP  P10 P10_c01.jpg scan_box=376,1616,794,1707 size=700x152
2026-12-01 11:04:48 UTC  CROP  P11 P11_c01.jpg scan_box=583,1703,743,1797 size=700x411
2026-12-01 11:04:48 UTC  CROP  P12 P12_c01.jpg scan_box=1099,1703,1537,1810 size=700x171
2026-12-01 11:04:48 UTC  CROP  P13 P13_c01.jpg scan_box=258,1768,895,1856 size=700x97
2026-12-01 11:04:48 UTC  CROP  P14 P14_c01.jpg scan_box=902,1789,1066,1879 size=700x384
2026-12-01 11:04:48 UTC  CROP  P15 P15_c01.jpg scan_box=763,1914,1401,2036 size=700x134
2026-12-01 11:04:49 UTC  CROP  P16 P16_c01.jpg scan_box=199,2056,447,2143 size=700x246
2026-12-01 11:04:49 UTC  CROP  P17 P17_c01.jpg scan_box=596,2113,1152,2208 size=700x120
2026-12-01 11:04:49 UTC  CROP  P18 P18_c01.jpg scan_box=611,2200,974,2284 size=700x162
2026-12-01 11:04:49 UTC  CROP  P18 P18_c02.jpg scan_box=39,602,439,699 size=700x170 on=page.jpg
2026-12-01 11:06:13 UTC  CROP  P02 P02_c05.jpg scan_box=1073,223,1664,327 size=700x123 on=page.jpg
2026-12-01 11:06:13 UTC  CROP  P17 P17_c02.jpg scan_box=1137,2099,1667,2199 size=700x132
2026-12-01 11:06:13 UTC  CROP  P17 P17_c03.jpg scan_box=1299,2193,1671,2286 size=700x175
2026-12-01 11:06:13 UTC  CROP  P18 P18_c03.jpg scan_box=135,2192,718,2332 size=700x168 on=page.jpg
2026-12-01 11:06:13 UTC  CROP  P18 P18_c04.jpg scan_box=626,2216,1181,2356 size=700x177 on=page.jpg
2026-12-01 11:06:13 UTC  CROP  P18 P18_c05.jpg scan_box=1153,2204,1664,2352 size=700x203 on=page.jpg
2026-12-01 11:06:57 UTC  READINGS  places=18 letters=34 seen_sha256=2d4b6953a421e194341920e182fd81b4392dab5268e89d2ea921ea357bfa31a0
2026-12-01 11:07:45 UTC  CROP  P06 P06_c03.jpg scan_box=1286,1041,1476,1112 size=700x262
2026-12-01 11:07:45 UTC  CROP  P08 P08_c02.jpg scan_box=303,1432,437,1497 size=700x340
2026-12-01 11:07:45 UTC  CROP  P14 P14_c02.jpg scan_box=1085,1784,1392,1866 size=700x187
2026-12-01 11:07:45 UTC  CROP  P15 P15_c02.jpg scan_box=204,1900,297,1982 size=700x617
2026-12-01 11:07:45 UTC  CROP  P16 P16_c02.jpg scan_box=612,1926,1021,2030 size=700x178
2026-12-01 11:07:45 UTC  CROP  P18 P18_c06.jpg scan_box=1040,2262,1194,2331 size=700x314
2026-12-01 11:09:32 UTC  APPLY  places=18 changed=9 page_sha256=c0d03f61820affdd1277dd1ee89bad98dec70d298006701cffa617b6d2023375 answers_sha256=b4f8d9e3356f4939587e9ee8b1c8649a31966ad5cd3fd4a9c55cb6bc75e00725 unknown_commands=0
2026-12-01 15:07:14 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=15
2026-12-01 15:08:00 UTC  READINGS  places=15 letters=28 seen_sha256=4b7b666ac40c09a5b1cd2e39d75af0236c227f2bac18f11693b63751450563f5
2026-12-01 15:08:53 UTC  APPLY  places=15 changed=9 page_sha256=c0d03f61820affdd1277dd1ee89bad98dec70d298006701cffa617b6d2023375 answers_sha256=e8377b63bc66bebd8e14ad69b490bf2b0818748aa668385e79bf66b5e2aecd0b unknown_commands=0
2026-12-01 15:08:55 UTC  DONE  all conditions hold
2026-12-01 15:44:54 UTC  DONE  all conditions hold
```
