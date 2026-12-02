# How the run worked: Q34_02_34_179

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_02_34_179

Page: cote 34, scan 179. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 16 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 20 |
| low | 4 |
| medium | 12 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 26 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:27 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=66
2026-12-02 08:50:54 UTC  CROP  P03 P03_c01.jpg scan_box=291,119,755,177 size=700x88
2026-12-02 08:50:54 UTC  CROP  P04 P04_c01.jpg scan_box=1145,116,1396,169 size=700x148
2026-12-02 08:50:54 UTC  CROP  P05 P05_c01.jpg scan_box=1428,113,1624,171 size=700x207
2026-12-02 08:50:55 UTC  CROP  P06 P06_c01.jpg scan_box=207,154,422,198 size=700x143
2026-12-02 08:50:55 UTC  CROP  P07 P07_c01.jpg scan_box=413,142,927,192 size=700x68
2026-12-02 08:50:55 UTC  CROP  P08 P08_c01.jpg scan_box=610,207,699,251 size=700x346
2026-12-02 08:50:55 UTC  CROP  P09 P09_c01.jpg scan_box=926,202,1017,250 size=700x369
2026-12-02 08:50:56 UTC  CROP  P10 P10_c01.jpg scan_box=1342,159,1650,251 size=700x209
2026-12-02 08:50:56 UTC  CROP  P11 P11_c01.jpg scan_box=237,324,521,392 size=700x168
2026-12-02 08:50:56 UTC  CROP  P12 P12_c01.jpg scan_box=1217,283,1603,363 size=700x145
2026-12-02 08:50:56 UTC  CROP  P13 P13_c01.jpg scan_box=229,402,492,466 size=700x170
2026-12-02 08:50:57 UTC  CROP  P15 P15_c01.jpg scan_box=247,539,417,609 size=700x288
2026-12-02 08:50:57 UTC  CROP  P20 P20_c01.jpg scan_box=1505,497,1601,569 size=700x525
2026-12-02 08:50:57 UTC  CROP  P24 P24_c01.jpg scan_box=809,729,981,803 size=700x301
2026-12-02 08:50:57 UTC  CROP  P28 P28_c01.jpg scan_box=249,950,363,1016 size=700x405
2026-12-02 08:50:57 UTC  CROP  P29 P29_c01.jpg scan_box=684,901,774,967 size=700x513
2026-12-02 08:50:57 UTC  CROP  P30 P30_c01.jpg scan_box=1238,864,1306,924 size=700x618
2026-12-02 08:50:57 UTC  CROP  P31 P31_c01.jpg scan_box=1566,856,1658,916 size=700x457
2026-12-02 08:51:47 UTC  CROP  P32 P32_c01.jpg scan_box=494,982,938,1066 size=700x132
2026-12-02 08:51:47 UTC  CROP  P33 P33_c01.jpg scan_box=1165,1031,1657,1131 size=700x142
2026-12-02 08:51:47 UTC  CROP  P35 P35_c01.jpg scan_box=1208,1150,1350,1220 size=700x345
2026-12-02 08:51:48 UTC  CROP  P37 P37_c01.jpg scan_box=551,1251,1002,1326 size=700x116
2026-12-02 08:51:48 UTC  CROP  P39 P39_c01.jpg scan_box=395,1390,509,1481 size=700x559
2026-12-02 08:51:48 UTC  CROP  P40 P40_c01.jpg scan_box=538,1407,705,1486 size=700x331
2026-12-02 08:51:48 UTC  CROP  P41 P41_c01.jpg scan_box=1440,1346,1648,1430 size=700x283
2026-12-02 08:51:48 UTC  CROP  P44 P44_c01.jpg scan_box=1197,1396,1426,1502 size=700x324
2026-12-02 08:51:48 UTC  CROP  P46 P46_c01.jpg scan_box=1010,1539,1103,1611 size=700x542
2026-12-02 08:51:49 UTC  CROP  P47 P47_c01.jpg scan_box=269,1624,490,1730 size=700x336
2026-12-02 08:51:49 UTC  CROP  P54 P54_c01.jpg scan_box=1131,1747,1253,1830 size=700x476
2026-12-02 08:51:49 UTC  CROP  P56 P56_c01.jpg scan_box=1346,1725,1460,1813 size=700x540
2026-12-02 08:51:49 UTC  CROP  P59 P59_c01.jpg scan_box=842,1824,1340,1900 size=700x107
2026-12-02 08:51:49 UTC  CROP  P60 P60_c01.jpg scan_box=1214,1881,1280,1961 size=578x700
2026-12-02 08:51:49 UTC  CROP  P63 P63_c01.jpg scan_box=1323,1961,1587,2031 size=700x186
2026-12-02 08:51:49 UTC  CROP  P67 P67_c01.jpg scan_box=95,1703,171,1862 size=335x700 on=G06
2026-12-02 08:51:50 UTC  CROP  P68 P68_c01.jpg scan_box=80,1900,198,1995 size=700x564 on=G06
2026-12-02 08:51:50 UTC  CROP  X01 X01_c01.jpg scan_box=641,571,1305,694 size=700x130 on=G03
2026-12-02 08:53:24 UTC  READINGS  places=36 letters=71 seen_sha256=173c1e363cfb73dfd50dfefd57c1f2eadf84e7e3c2c00d9c65e0eb3f8cc4b9fe
2026-12-02 08:55:46 UTC  CROP  P40 P40_c02.jpg scan_box=715,1377,1168,1464 size=700x134
2026-12-02 08:55:46 UTC  CROP  P43 P43_c01.jpg scan_box=432,1490,735,1576 size=700x199
2026-12-02 09:00:21 UTC  APPLY  places=36 changed=11 page_sha256=9b9b4110a9a8683f8d27454672a20381677e65b4f6dd18435e545ac9722ab8ea answers_sha256=e3ca843566842e5c1e5930baee0608c0975bb98472b53618b836e1d4d80d80eb unknown_commands=0
2026-12-02 09:00:21 UTC  DONE  all conditions hold
2026-12-02 09:02:43 UTC  DONE  all conditions hold
```
