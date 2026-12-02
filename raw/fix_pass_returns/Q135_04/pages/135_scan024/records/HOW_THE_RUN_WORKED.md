# How the run worked: Q135_04_135_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_04_135_024

Page: cote 135, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:57 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=28
2026-12-02 09:13:51 UTC  CROP  P01 P01_c01.jpg scan_box=554,62,866,141 size=700x177
2026-12-02 09:13:51 UTC  CROP  P02 P02_c01.jpg scan_box=471,144,1122,268 size=700x133
2026-12-02 09:13:51 UTC  CROP  P06 P06_c01.jpg scan_box=505,760,910,837 size=700x133
2026-12-02 09:13:51 UTC  CROP  P06 P06_c02.jpg scan_box=864,755,1617,874 size=700x111
2026-12-02 09:13:51 UTC  CROP  P07 P07_c01.jpg scan_box=598,881,1060,1042 size=700x244
2026-12-02 09:13:51 UTC  CROP  P07 P07_c02.jpg scan_box=609,1040,1057,1152 size=700x175
2026-12-02 09:13:52 UTC  CROP  P09 P09_c01.jpg scan_box=736,1228,1109,1309 size=700x152
2026-12-02 09:13:52 UTC  CROP  P11 P11_c01.jpg scan_box=1249,1376,1619,1472 size=700x182
2026-12-02 09:13:52 UTC  CROP  P12 P12_c01.jpg scan_box=608,1484,1003,1565 size=700x144
2026-12-02 09:13:52 UTC  CROP  P13 P13_c01.jpg scan_box=367,1562,725,1651 size=700x174
2026-12-02 09:13:52 UTC  CROP  P15 P15_c01.jpg scan_box=758,1637,1018,1732 size=700x256
2026-12-02 09:13:52 UTC  CROP  P17 P17_c01.jpg scan_box=321,1748,559,1846 size=700x288
2026-12-02 09:13:52 UTC  CROP  P18 P18_c01.jpg scan_box=1148,1722,1585,1813 size=700x146
2026-12-02 09:13:53 UTC  CROP  P19 P19_c01.jpg scan_box=622,1816,759,1887 size=700x363
2026-12-02 09:13:53 UTC  CROP  P20 P20_c01.jpg scan_box=783,1808,1069,1893 size=700x208
2026-12-02 09:13:53 UTC  CROP  P21 P21_c01.jpg scan_box=1049,1807,1183,1905 size=700x512
2026-12-02 09:13:53 UTC  CROP  P22 P22_c01.jpg scan_box=1191,1801,1655,1924 size=700x186
2026-12-02 09:13:53 UTC  CROP  P23 P23_c01.jpg scan_box=625,1910,962,2008 size=700x204
2026-12-02 09:13:53 UTC  CROP  P24 P24_c01.jpg scan_box=1041,1909,1546,2013 size=700x144
2026-12-02 09:13:54 UTC  CROP  P25 P25_c01.jpg scan_box=396,2067,499,2156 size=700x605
2026-12-02 09:13:54 UTC  CROP  P26 P26_c01.jpg scan_box=506,2064,733,2152 size=700x271
2026-12-02 09:13:54 UTC  CROP  P27 P27_c01.jpg scan_box=1190,2059,1648,2177 size=700x180
2026-12-02 09:13:54 UTC  CROP  P28 P28_c01.jpg scan_box=627,2230,1291,2328 size=700x103
2026-12-02 09:13:54 UTC  CROP  P28 P28_c02.jpg scan_box=1383,2212,1534,2325 size=700x524
2026-12-02 09:15:54 UTC  READINGS  places=21 letters=41 seen_sha256=54f5b15950280134b9bf62078651eb81a54df4e842cb6b2ab0c8be826d792164
2026-12-02 09:18:08 UTC  CROP  P06 P06_c03.jpg scan_box=860,807,1149,876 size=700x167 on=G03
2026-12-02 09:18:09 UTC  CROP  X01 X01_c01.jpg scan_box=615,207,1066,334 size=700x197 on=G01
2026-12-02 09:18:09 UTC  CROP  X02 X02_c01.jpg scan_box=1210,1309,1460,1384 size=700x210 on=G05
2026-12-02 09:20:38 UTC  APPLY  places=21 changed=11 page_sha256=42ef2a9c19de421a41ea07f207f9fa4a6d342c1aee6250b1a378546bd8cc9d1e answers_sha256=b7744119604bc3210e72ad44a7942ada8235583470bd2e5172a63c9cdc919178 unknown_commands=0
2026-12-02 09:20:38 UTC  DONE  all conditions hold
2026-12-02 09:37:27 UTC  DONE  all conditions hold
```
