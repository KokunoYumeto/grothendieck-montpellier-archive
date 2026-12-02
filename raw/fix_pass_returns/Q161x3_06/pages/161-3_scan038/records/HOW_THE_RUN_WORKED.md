# How the run worked: Q161x3_06_161-3_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_06_161-3_038

Page: cote 161-3, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:17 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=31
2026-12-02 08:38:14 UTC  CROP  P01 P01_c01.jpg scan_box=743,250,827,338 size=668x700
2026-12-02 08:38:14 UTC  CROP  P01 P01_c02.jpg scan_box=1302,251,1394,333 size=700x624
2026-12-02 08:38:15 UTC  CROP  P02 P02_c01.jpg scan_box=684,338,763,394 size=700x496
2026-12-02 08:38:15 UTC  CROP  P03 P03_c01.jpg scan_box=788,342,948,404 size=700x271
2026-12-02 08:38:15 UTC  CROP  P06 P06_c01.jpg scan_box=635,472,943,540 size=700x155
2026-12-02 08:38:15 UTC  CROP  P08 P08_c01.jpg scan_box=638,585,1038,655 size=700x122
2026-12-02 08:38:15 UTC  CROP  P09 P09_c01.jpg scan_box=219,733,683,815 size=700x124
2026-12-02 08:38:16 UTC  CROP  P10 P10_c01.jpg scan_box=234,818,339,890 size=700x480
2026-12-02 08:38:16 UTC  CROP  P11 P11_c01.jpg scan_box=1121,799,1228,894 size=700x621
2026-12-02 08:38:16 UTC  CROP  P11 P11_c02.jpg scan_box=1344,816,1482,890 size=700x375
2026-12-02 08:38:16 UTC  CROP  P12 P12_c01.jpg scan_box=427,880,531,993 size=644x700
2026-12-02 08:38:16 UTC  CROP  P14 P14_c01.jpg scan_box=352,985,468,1064 size=700x477
2026-12-02 08:38:16 UTC  CROP  P15 P15_c01.jpg scan_box=480,985,770,1057 size=700x174
2026-12-02 08:38:17 UTC  CROP  P16 P16_c01.jpg scan_box=904,979,997,1059 size=700x602
2026-12-02 08:38:17 UTC  CROP  P17 P17_c01.jpg scan_box=915,1061,1049,1168 size=700x559
2026-12-02 08:38:17 UTC  CROP  P17 P17_c02.jpg scan_box=811,1070,984,1267 size=615x700
2026-12-02 08:38:18 UTC  CROP  P19 P19_c01.jpg scan_box=571,1346,797,1430 size=700x260
2026-12-02 08:38:18 UTC  CROP  P20 P20_c01.jpg scan_box=870,1435,1103,1512 size=700x231
2026-12-02 08:38:18 UTC  CROP  P21 P21_c01.jpg scan_box=1183,1386,1419,1505 size=700x353
2026-12-02 08:38:18 UTC  CROP  P22 P22_c01.jpg scan_box=1381,1423,1621,1500 size=700x225
2026-12-02 08:38:19 UTC  CROP  P24 P24_c01.jpg scan_box=1136,1573,1260,1648 size=700x423
2026-12-02 08:38:19 UTC  CROP  P24 P24_c02.jpg scan_box=693,1633,850,1714 size=700x361
2026-12-02 08:38:19 UTC  CROP  P25 P25_c01.jpg scan_box=1239,1710,1327,1772 size=700x493
2026-12-02 08:38:19 UTC  CROP  P26 P26_c01.jpg scan_box=905,1785,995,1851 size=700x513
2026-12-02 08:38:19 UTC  CROP  P26 P26_c02.jpg scan_box=1085,1844,1262,1919 size=700x297
2026-12-02 08:38:20 UTC  CROP  P27 P27_c01.jpg scan_box=1077,1913,1145,1977 size=700x659
2026-12-02 08:38:20 UTC  CROP  P28 P28_c01.jpg scan_box=1139,1900,1214,1946 size=700x429
2026-12-02 08:38:20 UTC  CROP  P31 P31_c01.jpg scan_box=942,2023,1196,2096 size=700x201
2026-12-02 08:38:20 UTC  CROP  P31 P31_c02.jpg scan_box=954,2116,1203,2198 size=700x231
2026-12-02 08:39:29 UTC  CROP  P11 P11_c03.jpg scan_box=1420,806,1670,891 size=700x238 on=G03
2026-12-02 08:39:29 UTC  CROP  P17 P17_c03.jpg scan_box=533,1050,802,1133 size=700x216
2026-12-02 08:39:29 UTC  CROP  P23 P23_c01.jpg scan_box=790,1513,1270,1570 size=700x83
2026-12-02 08:39:30 UTC  CROP  P01 P01_c03.jpg scan_box=1094,265,1242,319 size=700x255
2026-12-02 08:40:35 UTC  READINGS  places=25 letters=48 seen_sha256=56fd64088dff98cff5ec230be1b63c32791c7b4f3615bfd5acd9540249ba437b
2026-12-02 08:42:48 UTC  APPLY  places=25 changed=14 page_sha256=c146c1b53bbb48d76ecaabe0d16d004e5bc8919e64716cbc750e1f9e462f46ac answers_sha256=7f8b7aafb2642d6b21ae660c2cb110a1c73ad691a0fe629c1bac182fd4ba6d0e unknown_commands=0
2026-12-02 08:42:48 UTC  DONE  all conditions hold
2026-12-02 08:59:21 UTC  APPLY  places=25 changed=14 page_sha256=c146c1b53bbb48d76ecaabe0d16d004e5bc8919e64716cbc750e1f9e462f46ac answers_sha256=ee85967d5e078de066cc732439ec7dc6c3565fac1a7b3ce166c9f0502cdc4439 unknown_commands=0
2026-12-02 08:59:21 UTC  DONE  all conditions hold
2026-12-02 09:01:42 UTC  DONE  all conditions hold
```
