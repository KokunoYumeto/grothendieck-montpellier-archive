# How the run worked: Q58_06_58_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_06_58_025

Page: cote 58, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 11:22:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:27:45 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=19
2026-12-02 09:29:48 UTC  CROP  P01 P01_c01.jpg scan_box=764,365,1046,431 size=700x164
2026-12-02 09:29:48 UTC  CROP  P02 P02_c01.jpg scan_box=544,566,1065,672 size=700x142
2026-12-02 09:29:48 UTC  CROP  P02 P02_c02.jpg scan_box=951,562,1296,643 size=700x164
2026-12-02 09:29:48 UTC  CROP  P04 P04_c01.jpg scan_box=548,651,942,771 size=700x213
2026-12-02 09:29:48 UTC  CROP  P05 P05_c01.jpg scan_box=1355,692,1514,765 size=700x321
2026-12-02 09:29:49 UTC  CROP  P07 P07_c01.jpg scan_box=395,791,876,872 size=700x118
2026-12-02 09:29:49 UTC  CROP  P08 P08_c01.jpg scan_box=977,777,1223,895 size=700x336
2026-12-02 09:29:49 UTC  CROP  P09 P09_c01.jpg scan_box=1113,894,1236,969 size=700x427
2026-12-02 09:29:49 UTC  CROP  P10 P10_c01.jpg scan_box=1277,907,1633,1080 size=700x340
2026-12-02 09:29:49 UTC  CROP  P12 P12_c01.jpg scan_box=437,1349,545,1432 size=700x538
2026-12-02 09:29:49 UTC  CROP  P13 P13_c01.jpg scan_box=1189,1319,1643,1404 size=700x131
2026-12-02 09:29:50 UTC  CROP  P14 P14_c01.jpg scan_box=413,1475,601,1548 size=700x272
2026-12-02 09:29:50 UTC  CROP  P16 P16_c01.jpg scan_box=475,1521,794,1583 size=700x136
2026-12-02 09:29:50 UTC  CROP  P17 P17_c01.jpg scan_box=1133,1635,1599,1758 size=700x185
2026-12-02 09:29:50 UTC  CROP  P17 P17_c02.jpg scan_box=802,1720,1534,1837 size=700x112
2026-12-02 09:29:50 UTC  CROP  P18 P18_c01.jpg scan_box=505,1890,634,1960 size=700x380 on=G06
2026-12-02 09:29:50 UTC  CROP  P19 P19_c01.jpg scan_box=917,1900,1359,2047 size=700x233
2026-12-02 09:29:50 UTC  CROP  P19 P19_c02.jpg scan_box=1401,1888,1601,2046 size=700x553
2026-12-02 09:29:51 UTC  CROP  P22 P22_c01.jpg scan_box=41,757,351,1020 size=700x594 on=page.jpg
2026-12-02 09:29:51 UTC  CROP  P22 P22_c02.jpg scan_box=38,963,377,1192 size=700x473 on=page.jpg
2026-12-02 09:33:00 UTC  READINGS  places=18 letters=36 seen_sha256=71da3339456cbae5326276dd89029fe314e9e3e7511802e482862ddd8d9df58f
2026-12-02 09:35:26 UTC  CROP  P21 P21_c01.jpg scan_box=60,1686,389,1854 size=700x357
2026-12-02 09:38:11 UTC  APPLY  places=18 changed=11 page_sha256=54101e65b9aa017641c2e1c2f66425f14a600e1e5093bdac281b62fd78bdef0c answers_sha256=876bc1bc4c8da1d7def11b8541b31b9c044dd17fb34cbf8cdb5296167eb9c8e1 unknown_commands=0
2026-12-02 09:38:11 UTC  DONE  all conditions hold
2026-12-02 11:22:43 UTC  DONE  all conditions hold
```
