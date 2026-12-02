# How the run worked: Q105_02_105_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_02_105_040

Page: cote 105, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 09:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:51:32 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=33
2026-12-02 08:53:00 UTC  CROP  P02 P02_c01.jpg scan_box=535,226,1447,327 size=700x78
2026-12-02 08:53:01 UTC  CROP  P03 P03_c01.jpg scan_box=644,368,814,472 size=700x428
2026-12-02 08:53:01 UTC  CROP  P04 P04_c01.jpg scan_box=1261,448,1683,513 size=700x108
2026-12-02 08:53:01 UTC  CROP  P05 P05_c01.jpg scan_box=733,453,1090,579 size=700x247
2026-12-02 08:53:01 UTC  CROP  P06 P06_c01.jpg scan_box=1062,509,1685,579 size=700x79
2026-12-02 08:53:01 UTC  CROP  P07 P07_c01.jpg scan_box=714,564,1522,679 size=700x100
2026-12-02 08:53:01 UTC  CROP  P08 P08_c01.jpg scan_box=490,841,788,961 size=700x282
2026-12-02 08:53:02 UTC  CROP  P09 P09_c01.jpg scan_box=776,822,1209,915 size=700x150
2026-12-02 08:53:02 UTC  CROP  P10 P10_c01.jpg scan_box=1506,759,1910,854 size=700x165
2026-12-02 08:53:02 UTC  CROP  P13 P13_c01.jpg scan_box=539,921,759,1041 size=700x382
2026-12-02 08:53:02 UTC  CROP  P14 P14_c01.jpg scan_box=751,912,1015,1041 size=700x342
2026-12-02 08:53:02 UTC  CROP  P14 P14_c02.jpg scan_box=1005,906,1345,1016 size=700x226
2026-12-02 08:53:03 UTC  CROP  P16 P16_c01.jpg scan_box=265,1222,617,1340 size=700x235
2026-12-02 08:53:03 UTC  CROP  P17 P17_c01.jpg scan_box=486,1386,802,1530 size=700x319
2026-12-02 08:53:03 UTC  CROP  P18 P18_c01.jpg scan_box=306,1517,552,1640 size=700x350
2026-12-02 08:53:03 UTC  CROP  P19 P19_c01.jpg scan_box=613,1505,796,1631 size=700x482
2026-12-02 08:53:03 UTC  CROP  P20 P20_c01.jpg scan_box=851,1474,992,1604 size=700x645
2026-12-02 08:53:03 UTC  CROP  P21 P21_c01.jpg scan_box=1115,1458,1649,1595 size=700x180
2026-12-02 08:53:04 UTC  CROP  P24 P24_c01.jpg scan_box=1416,1772,1669,1890 size=700x326
2026-12-02 08:53:04 UTC  CROP  P25 P25_c01.jpg scan_box=424,1928,931,2063 size=700x186
2026-12-02 08:53:04 UTC  CROP  P26 P26_c01.jpg scan_box=897,1926,1107,2046 size=700x400
2026-12-02 08:53:04 UTC  CROP  P27 P27_c01.jpg scan_box=974,1872,1338,1997 size=700x240
2026-12-02 08:53:04 UTC  CROP  P32 P32_c01.jpg scan_box=371,2711,599,2811 size=700x307
2026-12-02 08:53:04 UTC  CROP  P34 P34_c01.jpg scan_box=44,505,275,720 size=700x652 on=G01
2026-12-02 08:53:05 UTC  CROP  P35 P35_c01.jpg scan_box=5,1528,312,1903 size=573x700 on=page.jpg
2026-12-02 08:53:05 UTC  CROP  P36 P36_c01.jpg scan_box=5,1783,457,2298 size=614x700 on=page.jpg
2026-12-02 08:53:05 UTC  CROP  P36 P36_c02.jpg scan_box=0,2204,463,2766 size=577x700 on=page.jpg
2026-12-02 08:54:24 UTC  CROP  P04 P04_c02.jpg scan_box=1234,421,1706,488 size=700x99
2026-12-02 08:54:24 UTC  CROP  P10 P10_c02.jpg scan_box=1506,755,1703,856 size=700x359
2026-12-02 08:54:24 UTC  CROP  P14 P14_c03.jpg scan_box=1109,938,1252,1066 size=700x627
2026-12-02 08:54:24 UTC  CROP  P32 P32_c02.jpg scan_box=344,2744,588,2842 size=700x281
2026-12-02 08:55:24 UTC  READINGS  places=25 letters=50 seen_sha256=56900b2abbe7c1f67013820bdec29a52ad1d1de8b67f70d59ff7de6a4211659d
2026-12-02 08:59:25 UTC  APPLY  places=25 changed=8 page_sha256=8e059316fdc855434a1b5ca276d6cf048a6eed004a009ba730357fe4ab62c101 answers_sha256=e20383ef9281943c2512738bc5ae648f7fc2e28bedcf2efd8fe13576017beda5 unknown_commands=0
2026-12-02 08:59:26 UTC  DONE  all conditions hold
2026-12-02 09:05:01 UTC  APPLY  places=25 changed=8 page_sha256=fc23bca033e18c996bf225cb09e3f7ae472c872a38d44d088800180dece19a0c answers_sha256=e20383ef9281943c2512738bc5ae648f7fc2e28bedcf2efd8fe13576017beda5 unknown_commands=0
2026-12-02 09:05:01 UTC  DONE  all conditions hold
2026-12-02 09:13:59 UTC  DONE  all conditions hold
```
