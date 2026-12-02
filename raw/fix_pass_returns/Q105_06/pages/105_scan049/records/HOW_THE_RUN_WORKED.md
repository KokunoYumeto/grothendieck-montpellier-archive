# How the run worked: Q105_06_105_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_06_105_049

Page: cote 105, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:58 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=26
2026-12-02 08:42:17 UTC  CROP  P01 P01_c01.jpg scan_box=834,146,1061,221 size=700x231
2026-12-02 08:42:17 UTC  CROP  P02 P02_c01.jpg scan_box=989,146,1057,217 size=670x700
2026-12-02 08:42:17 UTC  CROP  P03 P03_c01.jpg scan_box=448,220,700,369 size=700x414
2026-12-02 08:42:18 UTC  CROP  P03 P03_c02.jpg scan_box=451,364,1049,469 size=700x123
2026-12-02 08:42:18 UTC  CROP  P04 P04_c01.jpg scan_box=537,502,1054,618 size=700x157
2026-12-02 08:42:18 UTC  CROP  P06 P06_c01.jpg scan_box=443,1098,1243,1590 size=700x430 on=G02
2026-12-02 08:42:18 UTC  CROP  P08 P08_c01.jpg scan_box=542,1596,1008,1796 size=700x300 on=G03
2026-12-02 08:42:18 UTC  CROP  P09 P09_c01.jpg scan_box=999,1776,1215,1866 size=700x292 on=G03
2026-12-02 08:42:18 UTC  CROP  P11 P11_c01.jpg scan_box=541,1889,1028,2147 size=700x371 on=G03
2026-12-02 08:42:19 UTC  CROP  P12 P12_c01.jpg scan_box=1185,1875,1512,1973 size=700x210 on=G03
2026-12-02 08:42:19 UTC  CROP  P13 P13_c01.jpg scan_box=1776,69,2015,159 size=700x264 on=G01
2026-12-02 08:42:19 UTC  CROP  P15 P15_c01.jpg scan_box=2128,162,2589,262 size=700x152 on=G01
2026-12-02 08:42:19 UTC  CROP  P16 P16_c01.jpg scan_box=1840,890,2192,992 size=700x203
2026-12-02 08:42:19 UTC  CROP  P17 P17_c01.jpg scan_box=2703,305,2939,402 size=700x288 on=G01
2026-12-02 08:42:20 UTC  CROP  P18 P18_c01.jpg scan_box=1837,396,2058,535 size=700x440 on=G01
2026-12-02 08:42:20 UTC  CROP  P20 P20_c01.jpg scan_box=2293,1121,2790,1256 size=700x190
2026-12-02 08:42:20 UTC  CROP  P21 P21_c01.jpg scan_box=1582,1387,2162,1579 size=700x232
2026-12-02 08:42:20 UTC  CROP  P23 P23_c01.jpg scan_box=2060,1525,2151,1667 size=449x700 on=G03
2026-12-02 08:42:21 UTC  CROP  P24 P24_c01.jpg scan_box=2171,1508,2803,1636 size=700x142
2026-12-02 08:42:21 UTC  CROP  P25 P25_c01.jpg scan_box=2297,1616,2443,1700 size=700x403
2026-12-02 08:42:21 UTC  CROP  P26 P26_c01.jpg scan_box=1709,1781,2205,1898 size=700x165
2026-12-02 08:42:21 UTC  CROP  P28 P28_c01.jpg scan_box=1432,1462,1934,2029 size=620x700 on=M01
2026-12-02 08:42:22 UTC  CROP  P29 P29_c01.jpg scan_box=2406,1975,2960,2223 size=700x313
2026-12-02 08:43:48 UTC  CROP  P16 P16_c02.jpg scan_box=2280,236,2460,326 size=700x350 on=G01
2026-12-02 08:43:49 UTC  CROP  P06 P06_c02.jpg scan_box=621,1077,912,1207 size=700x313 on=G02
2026-12-02 08:43:49 UTC  CROP  X01 X01_c01.jpg scan_box=2171,62,2336,160 size=700x416 on=G01
2026-12-02 08:45:52 UTC  READINGS  places=22 letters=42 seen_sha256=6ded9dcb1aad9a034958551fc06c1608a3e096edb826a3e86a8ba05ec8e0f691
2026-12-02 08:48:34 UTC  CROP  P12 P12_c02.jpg scan_box=1323,1889,1542,1984 size=700x304 on=G03
2026-12-02 08:48:34 UTC  CROP  X02 X02_c01.jpg scan_box=555,58,828,145 size=700x223 on=G01
2026-12-02 08:48:34 UTC  CROP  X03 X03_c01.jpg scan_box=2099,1619,2315,1742 size=700x399 on=G03
2026-12-02 08:49:07 UTC  CROP  X04 X04_c01.jpg scan_box=501,1811,736,1890 size=700x235 on=G03
2026-12-02 08:52:32 UTC  APPLY  places=22 changed=19 page_sha256=c304350b7611f9c5af39c49c104d8f0fc361cfb29af31ff90edef0ef95143a6d answers_sha256=10205912f6411730afe7202f181ac23f0a63873b1d2498a361d43d629e2ec6b7 unknown_commands=4
2026-12-02 08:52:33 UTC  DONE  all conditions hold
2026-12-02 08:52:50 UTC  APPLY  places=22 changed=19 page_sha256=48b60dbaa9b314659484a2ec8f5c647394c40780e1a05e734d2ac18235afc150 answers_sha256=030192cb4e27ce6cd11421976db3d1a0d2ebf8661204be69390e921c44cf12fb unknown_commands=0
2026-12-02 08:52:50 UTC  DONE  all conditions hold
2026-12-02 09:32:07 UTC  DONE  all conditions hold
```
