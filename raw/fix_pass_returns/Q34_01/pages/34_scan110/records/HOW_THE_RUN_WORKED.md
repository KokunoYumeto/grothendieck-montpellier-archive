# How the run worked: Q34_01_34_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_01_34_110

Page: cote 34, scan 110. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: P02 (none (G01 x1.00)).

## The log

```
2026-12-02 08:43:32 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=23
2026-12-02 08:44:48 UTC  CROP  P03 P03_c01.jpg scan_box=1459,327,1644,397 size=700x265
2026-12-02 08:44:48 UTC  CROP  P04 P04_c01.jpg scan_box=1369,398,1500,466 size=700x363
2026-12-02 08:44:48 UTC  CROP  P05 P05_c01.jpg scan_box=353,487,489,547 size=700x309
2026-12-02 08:44:48 UTC  CROP  P06 P06_c01.jpg scan_box=704,540,948,634 size=700x270
2026-12-02 08:44:48 UTC  CROP  P06 P06_c02.jpg scan_box=566,633,998,700 size=700x109
2026-12-02 08:44:48 UTC  CROP  P07 P07_c01.jpg scan_box=853,723,1462,820 size=700x111
2026-12-02 08:44:49 UTC  CROP  P07 P07_c02.jpg scan_box=1108,797,1502,870 size=700x130
2026-12-02 08:44:49 UTC  CROP  P09 P09_c01.jpg scan_box=583,850,722,918 size=700x342
2026-12-02 08:44:49 UTC  CROP  P11 P11_c01.jpg scan_box=1574,837,1668,909 size=700x536
2026-12-02 08:44:49 UTC  CROP  P12 P12_c01.jpg scan_box=134,954,270,1042 size=700x453
2026-12-02 08:44:49 UTC  CROP  P13 P13_c01.jpg scan_box=394,940,619,1050 size=700x342
2026-12-02 08:44:49 UTC  CROP  P13 P13_c02.jpg scan_box=1181,938,1456,1034 size=700x244
2026-12-02 08:44:49 UTC  CROP  P14 P14_c01.jpg scan_box=1037,1371,1279,1487 size=700x336 on=G04
2026-12-02 08:44:50 UTC  CROP  P15 P15_c01.jpg scan_box=552,1324,1312,1423 size=700x91
2026-12-02 08:44:50 UTC  CROP  P15 P15_c02.jpg scan_box=1305,1299,1663,1406 size=700x209
2026-12-02 08:44:50 UTC  CROP  P16 P16_c01.jpg scan_box=254,1447,839,1547 size=700x120
2026-12-02 08:44:50 UTC  CROP  P17 P17_c01.jpg scan_box=250,1502,985,1599 size=700x92
2026-12-02 08:44:50 UTC  CROP  P18 P18_c01.jpg scan_box=820,1522,1532,1598 size=700x75
2026-12-02 08:44:50 UTC  CROP  P19 P19_c01.jpg scan_box=606,1590,1020,1688 size=700x166
2026-12-02 08:44:51 UTC  CROP  P19 P19_c02.jpg scan_box=1244,1569,1639,1678 size=700x193
2026-12-02 08:44:51 UTC  CROP  P20 P20_c01.jpg scan_box=607,1788,1042,1891 size=700x166
2026-12-02 08:44:51 UTC  CROP  P20 P20_c02.jpg scan_box=1200,1764,1672,1881 size=700x174
2026-12-02 08:44:51 UTC  CROP  P21 P21_c01.jpg scan_box=279,1905,970,1984 size=700x80
2026-12-02 08:44:51 UTC  CROP  P22 P22_c01.jpg scan_box=627,1952,1065,2022 size=700x112
2026-12-02 08:44:51 UTC  CROP  P22 P22_c02.jpg scan_box=1066,1901,1659,2014 size=700x133
2026-12-02 08:44:52 UTC  CROP  P23 P23_c01.jpg scan_box=1019,2014,1574,2100 size=700x108
2026-12-02 08:44:52 UTC  CROP  P24 P24_c01.jpg scan_box=66,806,304,889 size=700x244 on=G03
2026-12-02 08:45:52 UTC  CROP  P14 P14_c02.jpg scan_box=973,1113,1297,1232 size=700x257 on=G04
2026-12-02 08:46:40 UTC  READINGS  places=22 letters=43 seen_sha256=cf54faf11ce9bdf81aee6cfd80bad82db2a4763891a8eeccf47ea7e680494036
2026-12-02 08:50:47 UTC  APPLY  places=22 changed=12 page_sha256=5873ed90cf75bf892fb307f61f94143b3f5c662782fffa41447afc70fe5e88e5 answers_sha256=2b0a186398f0c2f0a75b112517df08986b2f0d8133d37b284862e79aa604901e unknown_commands=0
2026-12-02 08:50:48 UTC  DONE  all conditions hold
2026-12-02 09:01:02 UTC  DONE  all conditions hold
```
