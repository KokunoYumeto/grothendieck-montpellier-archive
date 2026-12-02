# How the run worked: Q34_02_34_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_02_34_149

Page: cote 34, scan 149. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 14 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:16 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=37
2026-12-02 08:21:54 UTC  CROP  P01 P01_c01.jpg scan_box=607,51,893,128 size=700x188
2026-12-02 08:21:54 UTC  CROP  P02 P02_c01.jpg scan_box=1441,64,1539,124 size=700x429
2026-12-02 08:21:54 UTC  CROP  P03 P03_c01.jpg scan_box=934,130,1018,175 size=700x375
2026-12-02 08:21:54 UTC  CROP  P05 P05_c01.jpg scan_box=419,162,756,211 size=700x102
2026-12-02 08:21:54 UTC  CROP  P06 P06_c01.jpg scan_box=1484,193,1672,272 size=700x294
2026-12-02 08:21:55 UTC  CROP  P09 P09_c01.jpg scan_box=423,369,865,443 size=700x117
2026-12-02 08:21:55 UTC  CROP  P10 P10_c01.jpg scan_box=487,459,653,546 size=700x367
2026-12-02 08:21:55 UTC  CROP  P10 P10_c02.jpg scan_box=836,460,1425,537 size=700x92
2026-12-02 08:21:55 UTC  CROP  P12 P12_c01.jpg scan_box=552,590,776,648 size=700x181
2026-12-02 08:21:55 UTC  CROP  P13 P13_c01.jpg scan_box=372,690,647,748 size=700x148
2026-12-02 08:21:55 UTC  CROP  P14 P14_c01.jpg scan_box=857,764,1066,832 size=700x228
2026-12-02 08:21:56 UTC  CROP  P15 P15_c01.jpg scan_box=635,864,816,951 size=700x336
2026-12-02 08:21:56 UTC  CROP  P16 P16_c01.jpg scan_box=565,1080,1052,1160 size=700x115
2026-12-02 08:21:56 UTC  CROP  P17 P17_c01.jpg scan_box=302,1234,570,1300 size=700x172
2026-12-02 08:21:56 UTC  CROP  P18 P18_c01.jpg scan_box=569,1234,1031,1336 size=700x155
2026-12-02 08:21:56 UTC  CROP  P18 P18_c02.jpg scan_box=1039,1218,1400,1317 size=700x192
2026-12-02 08:22:20 UTC  CROP  P19 P19_c01.jpg scan_box=638,1383,774,1447 size=700x329
2026-12-02 08:22:20 UTC  CROP  P20 P20_c01.jpg scan_box=1243,1323,1673,1403 size=700x130
2026-12-02 08:22:21 UTC  CROP  P23 P23_c01.jpg scan_box=311,1564,469,1623 size=700x261
2026-12-02 08:22:21 UTC  CROP  P24 P24_c01.jpg scan_box=709,1553,1207,1649 size=700x135
2026-12-02 08:22:21 UTC  CROP  P25 P25_c01.jpg scan_box=318,1757,434,1818 size=700x368
2026-12-02 08:22:21 UTC  CROP  P26 P26_c01.jpg scan_box=579,1743,969,1808 size=700x117
2026-12-02 08:22:21 UTC  CROP  P27 P27_c01.jpg scan_box=895,1781,1126,1844 size=700x191
2026-12-02 08:22:21 UTC  CROP  P28 P28_c01.jpg scan_box=313,1842,606,1942 size=700x239
2026-12-02 08:22:22 UTC  CROP  P30 P30_c01.jpg scan_box=1325,1779,1623,1888 size=700x256
2026-12-02 08:22:22 UTC  CROP  P31 P31_c01.jpg scan_box=461,1977,574,2024 size=700x291
2026-12-02 08:22:22 UTC  CROP  P32 P32_c01.jpg scan_box=483,1998,677,2068 size=700x253
2026-12-02 08:22:22 UTC  CROP  P35 P35_c01.jpg scan_box=1263,1958,1675,2013 size=700x93 on=G05
2026-12-02 08:23:51 UTC  READINGS  places=27 letters=49 seen_sha256=6facac0ef84db680235aa35a98958572f9e854a6ec58473c824ec1fae1fead4b
2026-12-02 08:25:53 UTC  CROP  P05 P05_c02.jpg scan_box=603,163,924,211 size=700x105
2026-12-02 08:25:53 UTC  CROP  P10 P10_c03.jpg scan_box=1036,454,1258,522 size=700x214
2026-12-02 08:25:53 UTC  CROP  P24 P24_c02.jpg scan_box=1397,1543,1572,1616 size=700x292
2026-12-02 08:25:54 UTC  CROP  X01 X01_c01.jpg scan_box=1271,195,1524,265 size=700x194 on=G01
2026-12-02 08:29:07 UTC  APPLY  places=27 changed=18 page_sha256=38ae070452915d2f732dcc8ddf6f0c19d8bae86ea8a7d9927c70b88973afc913 answers_sha256=0af958c778c9a8eaeb303c65b90c8413d22e3ccc8d8478868beac8d6138a156a unknown_commands=0
2026-12-02 08:29:07 UTC  DONE  all conditions hold
2026-12-02 09:02:43 UTC  DONE  all conditions hold
```
