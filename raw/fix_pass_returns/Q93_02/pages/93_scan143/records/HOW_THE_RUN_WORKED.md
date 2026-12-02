# How the run worked: Q93_02_93_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_02_93_143

Page: cote 93, scan 143. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:08 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-02 08:37:57 UTC  CROP  P01 P01_c01.jpg scan_box=722,55,970,144 size=700x251
2026-12-02 08:37:57 UTC  CROP  P03 P03_c01.jpg scan_box=571,330,744,425 size=700x384
2026-12-02 08:37:57 UTC  CROP  P04 P04_c01.jpg scan_box=1207,424,1326,505 size=700x476
2026-12-02 08:37:57 UTC  CROP  P05 P05_c01.jpg scan_box=749,510,873,590 size=700x452
2026-12-02 08:37:58 UTC  CROP  P06 P06_c01.jpg scan_box=566,602,743,682 size=700x316
2026-12-02 08:37:58 UTC  CROP  P06 P06_c02.jpg scan_box=272,624,363,707 size=700x638
2026-12-02 08:37:58 UTC  CROP  P08 P08_c01.jpg scan_box=768,682,958,750 size=700x251
2026-12-02 08:37:58 UTC  CROP  P09 P09_c01.jpg scan_box=267,753,823,825 size=700x91 on=G03
2026-12-02 08:37:58 UTC  CROP  P11 P11_c01.jpg scan_box=488,902,1186,987 size=700x85
2026-12-02 08:37:59 UTC  CROP  P12 P12_c01.jpg scan_box=590,1072,676,1146 size=700x602
2026-12-02 08:37:59 UTC  CROP  P12 P12_c02.jpg scan_box=1239,1028,1362,1121 size=700x529
2026-12-02 08:37:59 UTC  CROP  P13 P13_c01.jpg scan_box=374,1161,741,1227 size=700x126
2026-12-02 08:37:59 UTC  CROP  P14 P14_c01.jpg scan_box=859,1191,977,1267 size=700x451
2026-12-02 08:37:59 UTC  CROP  P15 P15_c01.jpg scan_box=924,1235,1135,1316 size=700x269
2026-12-02 08:37:59 UTC  CROP  P15 P15_c02.jpg scan_box=466,1268,663,1359 size=700x323
2026-12-02 08:38:00 UTC  CROP  P16 P16_c01.jpg scan_box=371,1396,444,1456 size=700x575
2026-12-02 08:38:00 UTC  CROP  P17 P17_c01.jpg scan_box=530,1376,607,1451 size=700x682
2026-12-02 08:38:00 UTC  CROP  P18 P18_c01.jpg scan_box=673,1517,858,1598 size=700x306
2026-12-02 08:38:00 UTC  CROP  P19 P19_c01.jpg scan_box=379,1625,576,1726 size=700x359
2026-12-02 08:38:00 UTC  CROP  P20 P20_c01.jpg scan_box=788,1727,930,1799 size=700x355
2026-12-02 08:38:01 UTC  CROP  P20 P20_c02.jpg scan_box=1088,1703,1205,1791 size=700x526
2026-12-02 08:38:01 UTC  CROP  P20 P20_c03.jpg scan_box=1347,1695,1470,1785 size=700x512
2026-12-02 08:38:01 UTC  CROP  P22 P22_c01.jpg scan_box=1115,1882,1365,1973 size=700x255
2026-12-02 08:38:01 UTC  CROP  P23 P23_c01.jpg scan_box=475,2052,706,2114 size=700x188
2026-12-02 08:38:01 UTC  CROP  P24 P24_c01.jpg scan_box=1111,2029,1254,2103 size=700x362
2026-12-02 08:38:01 UTC  CROP  P25 P25_c01.jpg scan_box=1355,2016,1455,2108 size=700x644
2026-12-02 08:39:18 UTC  READINGS  places=21 letters=42 seen_sha256=0a5cbda05eb55ddaf83ad8e6c3573e66795c493e38bd1cd960caf2e5abac1e44
2026-12-02 08:41:22 UTC  APPLY  places=21 changed=4 page_sha256=2a3203b03747c1ad599c0876475cfceb8778957f8d55ac1317d7f618791da98f answers_sha256=16df21c262eb9b6e4b35c8bdc722fac346f6134c4ad8933209d7c23d14bb5f1a unknown_commands=0
2026-12-02 08:41:22 UTC  DONE  all conditions hold
2026-12-02 09:04:56 UTC  DONE  all conditions hold
```
