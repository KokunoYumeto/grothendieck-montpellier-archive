# How the run worked: Q137_03_137_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_03_137_007

Page: cote 137, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 11:52:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:12 UTC  PLACES  places=31 pictures=8 his=0 placed_by_map=44
2026-12-03 11:46:37 UTC  CROP  P03 P03_c01.jpg scan_box=1112,66,1300,140 size=700x276
2026-12-03 11:46:37 UTC  CROP  P04 P04_c01.jpg scan_box=594,135,727,206 size=700x374
2026-12-03 11:46:37 UTC  CROP  P05 P05_c01.jpg scan_box=775,207,1122,283 size=700x153
2026-12-03 11:46:37 UTC  CROP  P07 P07_c01.jpg scan_box=445,450,536,523 size=700x562
2026-12-03 11:46:37 UTC  CROP  P08 P08_c01.jpg scan_box=465,525,716,601 size=700x212
2026-12-03 11:46:38 UTC  CROP  P11 P11_c01.jpg scan_box=971,506,1229,567 size=700x166
2026-12-03 11:46:38 UTC  CROP  P12 P12_c01.jpg scan_box=703,586,803,647 size=700x427
2026-12-03 11:46:38 UTC  CROP  P13 P13_c01.jpg scan_box=797,554,1097,651 size=700x226
2026-12-03 11:46:38 UTC  CROP  P15 P15_c01.jpg scan_box=671,656,836,731 size=700x318
2026-12-03 11:46:38 UTC  CROP  P17 P17_c01.jpg scan_box=1323,645,1490,703 size=700x243
2026-12-03 11:46:39 UTC  CROP  P19 P19_c01.jpg scan_box=637,731,801,804 size=700x312
2026-12-03 11:46:39 UTC  CROP  P22 P22_c01.jpg scan_box=1189,721,1384,795 size=700x266
2026-12-03 11:46:39 UTC  CROP  P23 P23_c01.jpg scan_box=727,898,940,955 size=700x187
2026-12-03 11:46:39 UTC  CROP  P24 P24_c01.jpg scan_box=304,972,604,1073 size=700x236
2026-12-03 11:46:39 UTC  CROP  P26 P26_c01.jpg scan_box=1348,936,1447,1022 size=700x608
2026-12-03 11:46:40 UTC  CROP  P27 P27_c01.jpg scan_box=828,1026,947,1125 size=700x582
2026-12-03 11:46:40 UTC  CROP  P28 P28_c01.jpg scan_box=922,999,1022,1135 size=515x700
2026-12-03 11:46:52 UTC  CROP  P30 P30_c01.jpg scan_box=1124,1048,1295,1122 size=700x303
2026-12-03 11:46:52 UTC  CROP  P31 P31_c01.jpg scan_box=514,1157,790,1264 size=700x271
2026-12-03 11:46:53 UTC  CROP  P32 P32_c01.jpg scan_box=714,1293,1006,1404 size=700x266
2026-12-03 11:46:53 UTC  CROP  P34 P34_c01.jpg scan_box=351,1538,477,1614 size=700x422
2026-12-03 11:46:54 UTC  CROP  P35 P35_c01.jpg scan_box=579,1610,772,1687 size=700x279
2026-12-03 11:46:54 UTC  CROP  P36 P36_c01.jpg scan_box=733,1644,1251,1755 size=700x150
2026-12-03 11:46:55 UTC  CROP  P38 P38_c01.jpg scan_box=738,1752,838,1822 size=700x490
2026-12-03 11:46:55 UTC  CROP  P40 P40_c01.jpg scan_box=322,1827,803,1920 size=700x135
2026-12-03 11:46:55 UTC  CROP  P41 P41_c01.jpg scan_box=1205,1846,1429,1921 size=700x234
2026-12-03 11:46:55 UTC  CROP  P42 P42_c01.jpg scan_box=527,1898,1183,1957 size=700x63
2026-12-03 11:46:56 UTC  CROP  P44 P44_c01.jpg scan_box=329,2062,494,2131 size=700x293
2026-12-03 11:46:56 UTC  CROP  P45 P45_c01.jpg scan_box=0,170,329,388 size=700x464 on=page.jpg
2026-12-03 11:46:56 UTC  CROP  P46 P46_c01.jpg scan_box=44,1650,341,2090 size=472x700 on=page.jpg
2026-12-03 11:48:36 UTC  READINGS  places=31 letters=58 seen_sha256=61fe1c6a0f4debfc9fcdef147208694da4db92f64cf16fd177018a9d71e5afc4
2026-12-03 11:50:52 UTC  CROP  P41 P41_c02.jpg scan_box=1089,1856,1430,1930 size=700x152
2026-12-03 11:50:52 UTC  CROP  P16 P16_c01.jpg scan_box=1115,626,1260,719 size=700x449
2026-12-03 11:50:52 UTC  CROP  P18 P18_c01.jpg scan_box=293,739,451,842 size=700x456
2026-12-03 11:52:58 UTC  APPLY  places=31 changed=21 page_sha256=135e99fb0c20cb541565180cecd70bd3359a85745a346be449b2ba771263b297 answers_sha256=55b20b21a41c3bc39a15a369fb47a10d9bc7d8329d27743386395f88456fb142 unknown_commands=0
2026-12-03 11:52:58 UTC  DONE  all conditions hold
```
