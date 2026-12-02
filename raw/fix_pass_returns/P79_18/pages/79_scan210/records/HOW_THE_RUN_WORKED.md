# How the run worked: P79_18_79_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_18_79_210

Page: cote 79, scan 210. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:10 UTC.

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
| a letter | 15 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:41 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=31
2026-12-02 08:05:14 UTC  CROP  P03 P03_c01.jpg scan_box=827,133,1085,225 size=700x250
2026-12-02 08:05:14 UTC  CROP  P02 P02_c01.jpg scan_box=755,143,831,185 size=700x387
2026-12-02 08:05:14 UTC  CROP  P06 P06_c01.jpg scan_box=963,202,1071,295 size=700x603
2026-12-02 08:05:14 UTC  CROP  P09 P09_c01.jpg scan_box=731,460,914,573 size=700x432
2026-12-02 08:05:14 UTC  CROP  P09 P09_c02.jpg scan_box=935,452,1157,568 size=700x366
2026-12-02 08:05:14 UTC  CROP  P10 P10_c01.jpg scan_box=1201,594,1631,668 size=700x120
2026-12-02 08:05:15 UTC  CROP  P12 P12_c01.jpg scan_box=516,772,679,886 size=700x490
2026-12-02 08:05:15 UTC  CROP  P13 P13_c01.jpg scan_box=356,1092,571,1174 size=700x267
2026-12-02 08:05:15 UTC  CROP  P15 P15_c01.jpg scan_box=974,1059,1317,1160 size=700x206
2026-12-02 08:05:15 UTC  CROP  P16 P16_c01.jpg scan_box=470,1213,882,1343 size=700x221
2026-12-02 08:05:15 UTC  CROP  P18 P18_c01.jpg scan_box=465,1405,657,1504 size=700x361
2026-12-02 08:05:15 UTC  CROP  P20 P20_c01.jpg scan_box=280,1471,593,1596 size=700x280
2026-12-02 08:05:15 UTC  CROP  P23 P23_c01.jpg scan_box=545,1649,639,1729 size=700x596 on=G04
2026-12-02 08:05:16 UTC  CROP  P23 P23_c02.jpg scan_box=812,1598,962,1693 size=700x443 on=G04
2026-12-02 08:05:16 UTC  CROP  P23 P23_c03.jpg scan_box=983,1598,1217,1689 size=700x272 on=G04
2026-12-02 08:05:16 UTC  CROP  P23 P23_c04.jpg scan_box=785,1685,953,1777 size=700x383 on=G04
2026-12-02 08:05:16 UTC  CROP  P23 P23_c05.jpg scan_box=745,1778,1093,1876 size=700x197 on=G04
2026-12-02 08:05:16 UTC  CROP  P23 P23_c06.jpg scan_box=1291,1730,1610,1820 size=700x197 on=G04
2026-12-02 08:05:16 UTC  CROP  P25 P25_c01.jpg scan_box=1067,1836,1256,1939 size=700x381
2026-12-02 08:05:16 UTC  CROP  P25 P25_c02.jpg scan_box=1440,1847,1644,1935 size=700x302
2026-12-02 08:05:17 UTC  CROP  P26 P26_c01.jpg scan_box=751,2017,982,2115 size=700x297
2026-12-02 08:05:17 UTC  CROP  P27 P27_c01.jpg scan_box=1244,1981,1329,2063 size=700x675
2026-12-02 08:05:17 UTC  CROP  P31 P31_c01.jpg scan_box=1032,2136,1114,2200 size=700x546
2026-12-02 08:05:17 UTC  CROP  P32 P32_c01.jpg scan_box=17,1786,293,2033 size=700x626
2026-12-02 08:05:17 UTC  CROP  P32 P32_c02.jpg scan_box=288,1679,463,1903 size=547x700
2026-12-02 08:06:02 UTC  CROP  P32 P32_c03.jpg scan_box=17,1878,407,2081 size=700x364
2026-12-02 08:07:04 UTC  READINGS  places=21 letters=40 seen_sha256=4044fecbe6d6f4f6c4cfc9faa9b605eba5c8ea48f7d6179fdf9d8f50cb55543d
2026-12-02 08:10:01 UTC  APPLY-STOPPED  rows P23 and P32 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 08:10:53 UTC  APPLY  places=21 changed=5 page_sha256=81775d56a5f8cc7feb0b087eb2ade850d24619c6567d6c03ac884155c9f8fe1d answers_sha256=f1a02f4efbbccc3c8b65b4c1e9f75253ce9eff946f2485a6e43f817eda676f02 unknown_commands=0
2026-12-02 08:10:53 UTC  DONE  all conditions hold
2026-12-02 08:28:10 UTC  DONE  all conditions hold
```
