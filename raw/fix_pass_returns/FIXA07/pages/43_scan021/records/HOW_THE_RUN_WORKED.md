# How the run worked: FIXA07_43_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA07_43_021

Page: cote 43, scan 21. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:24:41 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=0
2026-12-01 10:25:07 UTC  CROP  P01 P01_c01.jpg scan_box=182,49,446,145 size=700x255 on=page.jpg
2026-12-01 10:25:08 UTC  CROP  P02 P02_c01.jpg scan_box=1200,102,1490,217 size=700x278 on=page.jpg
2026-12-01 10:25:09 UTC  CROP  P02 P02_c02.jpg scan_box=701,99,1132,213 size=700x185 on=page.jpg
2026-12-01 10:25:10 UTC  CROP  P03 P03_c01.jpg scan_box=747,255,1197,396 size=700x219 on=page.jpg
2026-12-01 10:25:11 UTC  CROP  P03 P03_c02.jpg scan_box=789,415,1147,595 size=700x352 on=page.jpg
2026-12-01 10:25:12 UTC  CROP  P04 P04_c01.jpg scan_box=213,514,515,782 size=700x621 on=page.jpg
2026-12-01 10:25:29 UTC  CROP  P03 P03_c03.jpg scan_box=789,590,1334,709 size=700x153 on=page.jpg
2026-12-01 10:25:30 UTC  CROP  P03 P03_c04.jpg scan_box=1349,575,1677,721 size=700x312 on=page.jpg
2026-12-01 10:25:31 UTC  CROP  P05 P05_c01.jpg scan_box=196,751,319,909 size=545x700
2026-12-01 10:25:32 UTC  CROP  P06 P06_c01.jpg scan_box=632,772,1037,849 size=700x133 on=G03
2026-12-01 10:25:33 UTC  CROP  P06 P06_c02.jpg scan_box=1193,812,1628,926 size=700x183 on=page.jpg
2026-12-01 10:25:34 UTC  CROP  P06 P06_c03.jpg scan_box=1135,907,1567,1102 size=700x316 on=page.jpg
2026-12-01 10:25:35 UTC  CROP  P07 P07_c01.jpg scan_box=19,884,606,1048 size=700x196 on=page.jpg
2026-12-01 10:25:36 UTC  CROP  P07 P07_c02.jpg scan_box=76,1063,602,1151 size=700x117 on=page.jpg
2026-12-01 10:25:37 UTC  CROP  P08 P08_c01.jpg scan_box=76,1151,618,1258 size=700x138 on=page.jpg
2026-12-01 10:25:51 UTC  CROP  P08 P08_c02.jpg scan_box=1086,1149,1358,1285 size=700x350 on=G05
2026-12-01 10:25:52 UTC  CROP  P08 P08_c03.jpg scan_box=1344,1271,1558,1459 size=700x615 on=G05
2026-12-01 10:25:53 UTC  CROP  P09 P09_c01.jpg scan_box=202,1250,557,1514 size=700x521 on=page.jpg
2026-12-01 10:25:54 UTC  CROP  P10 P10_c01.jpg scan_box=761,1293,920,1373 size=700x352 on=G05
2026-12-01 10:25:55 UTC  CROP  P11 P11_c01.jpg scan_box=529,1288,1083,1517 size=700x289 on=page.jpg
2026-12-01 10:25:56 UTC  CROP  P12 P12_c01.jpg scan_box=167,1513,698,1700 size=700x247 on=page.jpg
2026-12-01 10:25:57 UTC  CROP  P12 P12_c02.jpg scan_box=251,1643,511,1822 size=700x482 on=page.jpg
2026-12-01 10:25:58 UTC  CROP  P13 P13_c01.jpg scan_box=972,1631,1368,1799 size=700x297 on=page.jpg
2026-12-01 10:25:59 UTC  CROP  P13 P13_c02.jpg scan_box=1360,1616,1670,1796 size=700x406 on=page.jpg
2026-12-01 10:26:00 UTC  CROP  P15 P15_c01.jpg scan_box=816,1997,1208,2090 size=700x166
2026-12-01 10:26:16 UTC  CROP  P14 P14_c01.jpg scan_box=209,1878,721,1999 size=700x165
2026-12-01 10:26:17 UTC  CROP  P14 P14_c02.jpg scan_box=861,1868,1386,1979 size=700x148
2026-12-01 10:26:18 UTC  CROP  P01 P01_c02.jpg scan_box=198,189,487,339 size=700x363 on=G01
2026-12-01 10:26:19 UTC  CROP  P03 P03_c05.jpg scan_box=961,279,1105,341 size=700x301 on=G01
2026-12-01 10:26:20 UTC  CROP  P13 P13_c03.jpg scan_box=905,1527,1435,1655 size=700x169 on=G06
2026-12-01 10:26:47 UTC  READINGS  places=15 letters=29 seen_sha256=ca048c633f2a0913ffc02245a4f506b8acb3f0266c8e59eb4b5415d0b705c49d
2026-12-01 10:27:12 UTC  CROP  P06 P06_c04.jpg scan_box=804,590,983,724 size=700x524 on=page.jpg
2026-12-01 10:27:13 UTC  CROP  P06 P06_c05.jpg scan_box=789,423,942,518 size=700x435 on=page.jpg
2026-12-01 10:27:14 UTC  CROP  P06 P06_c06.jpg scan_box=796,499,953,599 size=700x446 on=page.jpg
2026-12-01 10:27:15 UTC  CROP  P06 P06_c07.jpg scan_box=1257,991,1395,1083 size=700x467 on=page.jpg
2026-12-01 10:27:16 UTC  CROP  P04 P04_c02.jpg scan_box=232,701,335,797 size=700x652 on=page.jpg
2026-12-01 10:27:17 UTC  CROP  P08 P08_c04.jpg scan_box=328,1153,566,1211 size=700x171 on=G05
2026-12-01 10:27:18 UTC  CROP  P14 P14_c03.jpg scan_box=1391,1878,1616,1974 size=700x299
2026-12-01 10:27:19 UTC  CROP  P11 P11_c02.jpg scan_box=756,1443,1045,1520 size=700x187 on=G06
2026-12-01 10:28:19 UTC  APPLY  places=15 changed=11 page_sha256=ec02a4e42312e2c4e00a8990aa82d00afe356bd567a907aed8eba15e856f4926 answers_sha256=c05e777cb829a6bef8c1981bf1582bc122be867d06dff2f7bd22f3cf12346edb unknown_commands=0
2026-12-01 10:28:36 UTC  DONE  all conditions hold
2026-12-01 10:56:56 UTC  DONE  all conditions hold
2026-12-01 10:58:15 UTC  DONE  all conditions hold
```
