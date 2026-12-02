# How the run worked: Q55_01_55_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_01_55_005

Page: cote 55, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:31:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 29 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| PLAIN | 13 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 29 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 33 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:14 UTC  PLACES  places=35 pictures=8 his=0 placed_by_map=41
2026-12-02 09:07:02 UTC  CROP  P01 P01_c01.jpg scan_box=353,103,511,178 size=700x332
2026-12-02 09:07:02 UTC  CROP  P02 P02_c01.jpg scan_box=1547,101,1720,177 size=700x308 on=page.jpg
2026-12-02 09:07:02 UTC  CROP  P03 P03_c01.jpg scan_box=597,176,759,244 size=700x294
2026-12-02 09:07:02 UTC  CROP  P04 P04_c01.jpg scan_box=368,245,465,315 size=700x505
2026-12-02 09:07:02 UTC  CROP  P05 P05_c01.jpg scan_box=538,242,633,315 size=700x538
2026-12-02 09:07:02 UTC  CROP  P06 P06_c01.jpg scan_box=285,315,494,389 size=700x248
2026-12-02 09:07:03 UTC  CROP  P07 P07_c01.jpg scan_box=1238,309,1378,384 size=700x375
2026-12-02 09:07:03 UTC  CROP  P08 P08_c01.jpg scan_box=656,449,737,516 size=700x579
2026-12-02 09:07:03 UTC  CROP  P09 P09_c01.jpg scan_box=739,447,805,518 size=651x700
2026-12-02 09:07:03 UTC  CROP  P10 P10_c01.jpg scan_box=939,447,1023,518 size=700x592
2026-12-02 09:07:03 UTC  CROP  P11 P11_c01.jpg scan_box=737,517,862,580 size=700x353
2026-12-02 09:07:03 UTC  CROP  P12 P12_c01.jpg scan_box=1189,509,1352,582 size=700x313
2026-12-02 09:07:03 UTC  CROP  P13 P13_c01.jpg scan_box=574,646,720,708 size=700x297
2026-12-02 09:07:04 UTC  CROP  P14 P14_c01.jpg scan_box=1013,641,1235,715 size=700x233
2026-12-02 09:07:04 UTC  CROP  P15 P15_c01.jpg scan_box=1293,639,1648,714 size=700x148
2026-12-02 09:07:04 UTC  CROP  P16 P16_c01.jpg scan_box=431,982,618,1048 size=700x247
2026-12-02 09:07:04 UTC  CROP  P17 P17_c01.jpg scan_box=291,1047,559,1125 size=700x204
2026-12-02 09:07:04 UTC  CROP  P18 P18_c01.jpg scan_box=695,1042,1005,1122 size=700x181
2026-12-02 09:07:04 UTC  CROP  P19 P19_c01.jpg scan_box=1174,1054,1231,1114 size=665x700
2026-12-02 09:07:04 UTC  CROP  P20 P20_c01.jpg scan_box=1378,1051,1432,1114 size=600x700
2026-12-02 09:07:05 UTC  CROP  P21 P21_c01.jpg scan_box=948,1118,1118,1182 size=700x264
2026-12-02 09:07:05 UTC  CROP  P22 P22_c01.jpg scan_box=476,1188,713,1256 size=700x201
2026-12-02 09:07:05 UTC  CROP  P23 P23_c01.jpg scan_box=1435,1180,1538,1239 size=700x401
2026-12-02 09:07:05 UTC  CROP  P24 P24_c01.jpg scan_box=1226,1225,1368,1304 size=700x389
2026-12-02 09:07:05 UTC  CROP  P25 P25_c01.jpg scan_box=800,1320,868,1378 size=700x597
2026-12-02 09:07:05 UTC  CROP  P26 P26_c01.jpg scan_box=1375,1378,1587,1445 size=700x221
2026-12-02 09:07:05 UTC  CROP  P27 P27_c01.jpg scan_box=1095,1452,1192,1510 size=700x419
2026-12-02 09:07:06 UTC  CROP  P28 P28_c01.jpg scan_box=1296,1450,1354,1510 size=677x700
2026-12-02 09:07:06 UTC  CROP  P29 P29_c01.jpg scan_box=478,1592,540,1662 size=620x700
2026-12-02 09:07:06 UTC  CROP  P30 P30_c01.jpg scan_box=568,1620,834,1716 size=700x253
2026-12-02 09:07:06 UTC  CROP  P31 P31_c01.jpg scan_box=822,1623,1093,1717 size=700x243
2026-12-02 09:07:06 UTC  CROP  P35 P35_c01.jpg scan_box=1268,1723,1671,1784 size=700x106
2026-12-02 09:07:06 UTC  CROP  P43 P43_c01.jpg scan_box=3,866,353,1259 size=623x700 on=page.jpg
2026-12-02 09:07:07 UTC  CROP  P43 P43_c02.jpg scan_box=0,1180,346,1530 size=692x700 on=page.jpg
2026-12-02 09:07:07 UTC  CROP  P43 P43_c03.jpg scan_box=0,1427,322,1675 size=700x539 on=page.jpg
2026-12-02 09:07:07 UTC  CROP  P44 P44_c01.jpg scan_box=35,1847,338,2208 size=588x700 on=page.jpg
2026-12-02 09:07:07 UTC  CROP  P44 P44_c02.jpg scan_box=168,2047,581,2224 size=700x300 on=page.jpg
2026-12-02 09:07:07 UTC  CROP  P45 P45_c01.jpg scan_box=259,1961,683,2201 size=700x396 on=page.jpg
2026-12-02 09:07:07 UTC  CROP  P45 P45_c02.jpg scan_box=616,1969,1107,2204 size=700x335 on=page.jpg
2026-12-02 09:07:07 UTC  CROP  P46 P46_c01.jpg scan_box=1083,2075,1638,2208 size=700x168 on=page.jpg
2026-12-02 09:08:26 UTC  READINGS  places=35 letters=70 seen_sha256=9ae943a633b18c258b24c03043bbb20a860a3a75b6e9ee58c877b40fc9fcf8a5
2026-12-02 09:09:47 UTC  CROP  P35 P35_c02.jpg scan_box=1527,1721,1720,1797 size=700x276 on=page.jpg
2026-12-02 09:09:48 UTC  CROP  P26 P26_c02.jpg scan_box=1562,1380,1701,1448 size=700x342
2026-12-02 09:09:48 UTC  CROP  P43 P43_c04.jpg scan_box=3,1525,275,1730 size=700x528 on=page.jpg
2026-12-02 09:12:36 UTC  APPLY-STOPPED  row P44: the braces of the reading '\margin{\handwritten{\unsure{généraliser} en la formule $\dim\underline O_x\leq\dim\underline O_y+\dim\underline O_x$ \unsure{(sur la fibre}}' do not balance; mend 
2026-12-02 09:12:49 UTC  APPLY  places=35 changed=2 page_sha256=10a874788aa484528fab6fa624e47ad9549f37c414e5bcf2bdd74126a8372aeb answers_sha256=ebd4337ff314af7b8296ac913cd2be640af1ef24c39fd7c4162a059899b331d6 unknown_commands=0
2026-12-02 09:12:49 UTC  DONE  all conditions hold
2026-12-02 09:31:26 UTC  DONE  all conditions hold
```
