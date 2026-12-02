# How the run worked: Q105_01_105_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_01_105_030

Page: cote 105, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:00:26 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=32
2026-12-02 12:01:35 UTC  CROP  P02 P02_c01.jpg scan_box=888,229,1244,343 size=700x224
2026-12-02 12:01:35 UTC  CROP  P04 P04_c01.jpg scan_box=1485,321,1577,412 size=700x692
2026-12-02 12:01:36 UTC  CROP  P06 P06_c01.jpg scan_box=991,440,1159,545 size=700x438
2026-12-02 12:01:37 UTC  CROP  P07 P07_c01.jpg scan_box=558,567,640,676 size=527x700
2026-12-02 12:01:37 UTC  CROP  P08 P08_c01.jpg scan_box=1623,503,1894,663 size=700x413
2026-12-02 12:01:38 UTC  CROP  P09 P09_c01.jpg scan_box=864,684,1165,786 size=700x237
2026-12-02 12:01:38 UTC  CROP  P11 P11_c01.jpg scan_box=322,824,508,924 size=700x376
2026-12-02 12:01:39 UTC  CROP  P12 P12_c01.jpg scan_box=1112,767,1340,894 size=700x390
2026-12-02 12:01:40 UTC  CROP  P14 P14_c01.jpg scan_box=1840,713,2154,847 size=700x299
2026-12-02 12:01:40 UTC  CROP  P15 P15_c01.jpg scan_box=694,892,804,997 size=700x668
2026-12-02 12:01:41 UTC  CROP  P16 P16_c01.jpg scan_box=234,1031,462,1135 size=700x319
2026-12-02 12:01:42 UTC  CROP  P18 P18_c01.jpg scan_box=972,1252,1440,1412 size=700x239
2026-12-02 12:01:42 UTC  CROP  P20 P20_c01.jpg scan_box=1085,1451,1322,1556 size=700x310
2026-12-02 12:01:43 UTC  CROP  P23 P23_c01.jpg scan_box=1157,1602,1353,1719 size=700x418
2026-12-02 12:01:43 UTC  CROP  P24 P24_c01.jpg scan_box=115,1571,505,1825 size=700x456
2026-12-02 12:01:44 UTC  CROP  P25 P25_c01.jpg scan_box=503,1684,756,1918 size=700x647
2026-12-02 12:01:44 UTC  CROP  P26 P26_c01.jpg scan_box=1347,1847,1757,1968 size=700x207
2026-12-02 12:01:45 UTC  CROP  P27 P27_c01.jpg scan_box=818,2183,1134,2307 size=700x275
2026-12-02 12:01:45 UTC  CROP  P27 P27_c02.jpg scan_box=1361,2181,1602,2290 size=700x317
2026-12-02 12:01:46 UTC  CROP  P27 P27_c03.jpg scan_box=1807,2149,2206,2291 size=700x249
2026-12-02 12:01:46 UTC  CROP  P27 P27_c04.jpg scan_box=461,2289,828,2415 size=700x240
2026-12-02 12:01:47 UTC  CROP  P28 P28_c01.jpg scan_box=1617,2464,1832,2612 size=700x482
2026-12-02 12:01:47 UTC  CROP  P29 P29_c01.jpg scan_box=211,2651,359,2796 size=700x686
2026-12-02 12:01:48 UTC  CROP  P30 P30_c01.jpg scan_box=389,2651,583,2811 size=700x577
2026-12-02 12:01:49 UTC  CROP  P31 P31_c01.jpg scan_box=182,2790,377,2889 size=700x355
2026-12-02 12:01:49 UTC  CROP  P32 P32_c01.jpg scan_box=1536,2674,2084,2813 size=700x178
2026-12-02 12:01:50 UTC  CROP  P33 P33_c01.jpg scan_box=1705,1625,2025,1764 size=700x304 on=G03
2026-12-02 12:02:38 UTC  READINGS  places=24 letters=46 seen_sha256=515d5cc90ed1b56ada1c7f48b01b07cbdaba6a10e706db5c541a94e61d10e989
2026-12-02 12:04:06 UTC  CROP  X01 X01_c01.jpg scan_box=1061,347,1545,471 size=700x179 on=G01
2026-12-02 12:04:07 UTC  CROP  X02 X02_c01.jpg scan_box=1200,2680,1895,2838 size=700x159 on=G04
2026-12-02 12:04:42 UTC  CROP  X03 X03_c01.jpg scan_box=1647,1636,2025,1844 size=700x385 on=G03
2026-12-02 12:06:10 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 12:06:30 UTC  APPLY  places=24 changed=17 page_sha256=3f0f0c3ac82401c32731252e52563517a576939c8613ee6e8371be8fc342779e answers_sha256=4370637c63d1225bec82900ba628ca673fb3310dae6bd501c9f38486e0b2f254 unknown_commands=0
2026-12-02 12:06:30 UTC  DONE  all conditions hold
2026-12-02 12:14:44 UTC  APPLY  places=24 changed=17 page_sha256=3f0f0c3ac82401c32731252e52563517a576939c8613ee6e8371be8fc342779e answers_sha256=1102ad5eb48f5ed302e258ffa6d7b8bc5bceee7b93094592a9a37e9ebc0c16a2 unknown_commands=0
2026-12-02 12:14:44 UTC  DONE  all conditions hold
2026-12-02 12:15:36 UTC  DONE  all conditions hold
```
