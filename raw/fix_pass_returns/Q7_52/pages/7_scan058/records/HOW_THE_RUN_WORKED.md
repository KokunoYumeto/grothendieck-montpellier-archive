# How the run worked: Q7_52_7_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_52_7_058

Page: cote 7, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:31 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=22
2026-12-02 11:45:08 UTC  CROP  P01 P01_c01.jpg scan_box=992,63,1547,157 size=700x119
2026-12-02 11:45:08 UTC  CROP  P02 P02_c01.jpg scan_box=984,400,1084,486 size=700x602
2026-12-02 11:45:09 UTC  CROP  P04 P04_c01.jpg scan_box=410,946,898,1071 size=700x179
2026-12-02 11:45:09 UTC  CROP  P05 P05_c01.jpg scan_box=886,989,1081,1059 size=700x251
2026-12-02 11:45:09 UTC  CROP  P06 P06_c01.jpg scan_box=1211,1198,1369,1285 size=700x385
2026-12-02 11:45:09 UTC  CROP  P07 P07_c01.jpg scan_box=936,1306,1316,1390 size=700x155
2026-12-02 11:45:09 UTC  CROP  P08 P08_c01.jpg scan_box=1039,1374,1598,1474 size=700x125
2026-12-02 11:45:10 UTC  CROP  P09 P09_c01.jpg scan_box=1219,1478,1427,1557 size=700x266
2026-12-02 11:45:10 UTC  CROP  P10 P10_c01.jpg scan_box=249,1607,355,1682 size=700x495
2026-12-02 11:45:10 UTC  CROP  P11 P11_c01.jpg scan_box=681,1562,923,1672 size=700x318
2026-12-02 11:45:10 UTC  CROP  P12 P12_c01.jpg scan_box=844,1685,1446,1769 size=700x98
2026-12-02 11:45:11 UTC  CROP  P13 P13_c01.jpg scan_box=1037,1637,1556,1708 size=700x96
2026-12-02 11:45:11 UTC  CROP  P15 P15_c01.jpg scan_box=270,1867,576,1952 size=700x194
2026-12-02 11:45:11 UTC  CROP  P16 P16_c01.jpg scan_box=762,1859,1099,1933 size=700x154
2026-12-02 11:45:11 UTC  CROP  P17 P17_c01.jpg scan_box=843,1922,1002,1995 size=700x321
2026-12-02 11:45:12 UTC  CROP  P18 P18_c01.jpg scan_box=1034,1915,1239,1989 size=700x253
2026-12-02 11:45:12 UTC  CROP  P18 P18_c02.jpg scan_box=1295,1900,1497,1991 size=700x315
2026-12-02 11:45:12 UTC  CROP  P19 P19_c01.jpg scan_box=433,1968,804,2034 size=700x125
2026-12-02 11:45:13 UTC  CROP  P20 P20_c01.jpg scan_box=786,1994,970,2048 size=700x205
2026-12-02 11:45:13 UTC  CROP  P21 P21_c01.jpg scan_box=971,1957,1283,2035 size=700x175
2026-12-02 11:45:13 UTC  CROP  P22 P22_c01.jpg scan_box=904,2090,1424,2134 size=700x59
2026-12-02 11:46:41 UTC  CROP  P21 P21_c02.jpg scan_box=1506,1986,1645,2061 size=700x378
2026-12-02 11:46:41 UTC  CROP  P03 P03_c01.jpg scan_box=631,506,721,567 size=700x474
2026-12-02 11:46:41 UTC  CROP  P20 P20_c02.jpg scan_box=930,1978,1301,2028 size=700x94
2026-12-02 11:47:14 UTC  READINGS  places=20 letters=39 seen_sha256=99d87041d43f0f53ed36950eba64482fb16619efc9c8e12a731cae6ab2b78221
2026-12-02 11:49:24 UTC  CROP  P09 P09_c02.jpg scan_box=882,1482,1308,1560 size=700x128
2026-12-02 11:52:00 UTC  APPLY  places=20 changed=13 page_sha256=270c86acdbd078c320ab74771a42fda6b634bbc560b483423a844fe93cb99671 answers_sha256=4306369deca08f9b1c16609579f0eb7238afb0d334f5fa0080bfd69fdc7800f5 unknown_commands=0
2026-12-02 11:52:00 UTC  DONE  all conditions hold
2026-12-02 12:17:12 UTC  DONE  all conditions hold
```
