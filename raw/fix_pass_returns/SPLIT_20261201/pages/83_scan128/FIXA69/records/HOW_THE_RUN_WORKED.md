# How the run worked: FIXA69_83_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA69_83_128

Page: cote 83, scan 128. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:26:50 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=12
2026-12-01 15:27:25 UTC  CROP  P01 P01_c01.jpg scan_box=421,66,613,194 size=700x467
2026-12-01 15:27:25 UTC  CROP  P02 P02_c01.jpg scan_box=539,179,971,308 size=700x209
2026-12-01 15:27:25 UTC  CROP  P02 P02_c02.jpg scan_box=1031,177,1571,329 size=700x197
2026-12-01 15:27:25 UTC  CROP  P03 P03_c01.jpg scan_box=585,314,879,397 size=700x198
2026-12-01 15:27:25 UTC  CROP  P05 P05_c01.jpg scan_box=575,553,1053,687 size=700x196
2026-12-01 15:27:25 UTC  CROP  P05 P05_c02.jpg scan_box=1154,554,1474,685 size=700x287
2026-12-01 15:27:25 UTC  CROP  P06 P06_c01.jpg scan_box=166,728,327,794 size=700x287
2026-12-01 15:27:25 UTC  CROP  P07 P07_c01.jpg scan_box=441,693,847,801 size=700x186
2026-12-01 15:27:25 UTC  CROP  P08 P08_c01.jpg scan_box=443,805,556,901 size=700x595
2026-12-01 15:27:25 UTC  CROP  P09 P09_c01.jpg scan_box=650,806,789,894 size=700x443
2026-12-01 15:27:34 UTC  CROP  P10 P10_c01.jpg scan_box=795,1018,1119,1129 size=700x240
2026-12-01 15:27:34 UTC  CROP  P11 P11_c01.jpg scan_box=619,1243,1005,1427 size=700x334
2026-12-01 15:27:34 UTC  CROP  P11 P11_c02.jpg scan_box=1186,1273,1509,1435 size=700x351
2026-12-01 15:27:34 UTC  CROP  P16 P16_c01.jpg scan_box=255,1785,825,1898 size=700x139
2026-12-01 15:27:34 UTC  CROP  P16 P16_c02.jpg scan_box=822,1773,1241,1930 size=700x262
2026-12-01 15:27:34 UTC  CROP  P18 P18_c01.jpg scan_box=1170,2154,1511,2349 size=700x400
2026-12-01 15:27:35 UTC  CROP  P19 P19_c01.jpg scan_box=23,55,471,575 size=603x700 on=page.jpg
2026-12-01 15:27:35 UTC  CROP  P19 P19_c02.jpg scan_box=0,407,287,870 size=434x700 on=page.jpg
2026-12-01 15:27:35 UTC  CROP  P20 P20_c01.jpg scan_box=31,2015,471,2323 size=700x490 on=page.jpg
2026-12-01 15:27:35 UTC  CROP  P21 P21_c01.jpg scan_box=1377,1955,1673,2351 size=523x700 on=page.jpg
2026-12-01 15:27:35 UTC  CROP  P22 P22_c01.jpg scan_box=654,1947,1042,2275 size=700x592 on=page.jpg
2026-12-01 15:28:26 UTC  READINGS  places=16 letters=26 seen_sha256=df63441cbbcdfc178847d9e8ca77ba411964dc0c6733fd273c155559ba7b2ca4
2026-12-01 15:28:53 UTC  CROP  P02 P02_c03.jpg scan_box=1259,188,1426,323 size=700x566
2026-12-01 15:28:54 UTC  CROP  P02 P02_c04.jpg scan_box=1404,179,1622,328 size=700x478
2026-12-01 15:28:54 UTC  CROP  P16 P16_c03.jpg scan_box=954,1783,1176,1936 size=700x482
2026-12-01 15:28:54 UTC  CROP  P16 P16_c04.jpg scan_box=945,1862,1152,1950 size=700x298
2026-12-01 15:28:54 UTC  CROP  P19 P19_c03.jpg scan_box=0,139,539,766 size=602x700 on=page.jpg
2026-12-01 15:28:54 UTC  CROP  P19 P19_c04.jpg scan_box=23,379,351,854 size=483x700 on=page.jpg
2026-12-01 15:28:54 UTC  CROP  P20 P20_c02.jpg scan_box=31,2111,395,2279 size=700x323 on=page.jpg
2026-12-01 15:28:54 UTC  CROP  P18 P18_c02.jpg scan_box=666,2015,974,2259 size=700x555 on=page.jpg
2026-12-01 15:28:54 UTC  CROP  P21 P21_c02.jpg scan_box=1098,2115,1573,2351 size=700x348 on=page.jpg
2026-12-01 15:28:54 UTC  CROP  P11 P11_c03.jpg scan_box=1189,1287,1507,1432 size=700x319
2026-12-01 15:30:06 UTC  CROP  P02 P02_c05.jpg scan_box=1357,159,1677,327 size=700x368 on=page.jpg
2026-12-01 15:32:54 UTC  APPLY  places=16 changed=6 page_sha256=08cce620897c0cfd91be1efc667c5328fd920a38360e856f9b242b7651a94f29 answers_sha256=71bcebbc7a5a8518032457a3e0e0a0c724ad46a5ec03be3f5dee72fa9dccfe36 unknown_commands=0
2026-12-01 15:32:55 UTC  DONE  all conditions hold
2026-12-01 15:37:34 UTC  DONE  all conditions hold
```
