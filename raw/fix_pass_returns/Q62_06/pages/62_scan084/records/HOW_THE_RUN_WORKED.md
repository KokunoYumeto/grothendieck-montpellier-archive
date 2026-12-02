# How the run worked: Q62_06_62_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_06_62_084

Page: cote 62, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 12:03:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |

| decided by | places |
|---|---|
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:45 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-02 11:51:55 UTC  CROP  P01 P01_c01.jpg scan_box=872,86,1245,233 size=700x276
2026-12-02 11:51:56 UTC  CROP  P02 P02_c01.jpg scan_box=854,212,1206,298 size=700x171
2026-12-02 11:51:56 UTC  CROP  P03 P03_c01.jpg scan_box=1378,231,1539,346 size=700x500
2026-12-02 11:51:56 UTC  CROP  P04 P04_c01.jpg scan_box=725,301,800,372 size=700x663
2026-12-02 11:51:56 UTC  CROP  P05 P05_c01.jpg scan_box=1233,332,1298,405 size=623x700
2026-12-02 11:51:56 UTC  CROP  P06 P06_c01.jpg scan_box=1027,476,1269,608 size=700x382
2026-12-02 11:51:57 UTC  CROP  P07 P07_c01.jpg scan_box=1377,619,1509,716 size=700x514
2026-12-02 11:51:57 UTC  CROP  P08 P08_c01.jpg scan_box=634,713,851,808 size=700x306
2026-12-02 11:51:57 UTC  CROP  P08 P08_c02.jpg scan_box=1014,725,1651,811 size=700x95
2026-12-02 11:51:57 UTC  CROP  P09 P09_c01.jpg scan_box=313,879,376,980 size=437x700
2026-12-02 11:51:57 UTC  CROP  P10 P10_c01.jpg scan_box=401,870,936,989 size=700x156
2026-12-02 11:51:58 UTC  CROP  P11 P11_c01.jpg scan_box=721,904,905,994 size=700x342
2026-12-02 11:51:58 UTC  CROP  P12 P12_c01.jpg scan_box=1398,1050,1531,1117 size=700x353
2026-12-02 11:51:58 UTC  CROP  P13 P13_c01.jpg scan_box=720,1141,853,1256 size=700x605
2026-12-02 11:51:58 UTC  CROP  P13 P13_c02.jpg scan_box=898,1148,1220,1280 size=700x287
2026-12-02 11:51:58 UTC  CROP  P13 P13_c03.jpg scan_box=1342,1158,1638,1289 size=700x310
2026-12-02 11:51:59 UTC  CROP  P15 P15_c01.jpg scan_box=998,1379,1131,1456 size=700x405
2026-12-02 11:51:59 UTC  CROP  P16 P16_c01.jpg scan_box=1392,1466,1625,1553 size=700x261
2026-12-02 11:51:59 UTC  CROP  P17 P17_c01.jpg scan_box=868,1535,1076,1645 size=700x370
2026-12-02 11:51:59 UTC  CROP  P17 P17_c02.jpg scan_box=1070,1539,1494,1662 size=700x203
2026-12-02 11:51:59 UTC  CROP  P18 P18_c01.jpg scan_box=639,1657,860,1762 size=700x333
2026-12-02 11:52:00 UTC  CROP  P18 P18_c02.jpg scan_box=914,1649,1223,1729 size=700x181
2026-12-02 11:52:00 UTC  CROP  P19 P19_c01.jpg scan_box=861,1790,1218,1900 size=700x216
2026-12-02 11:52:00 UTC  CROP  P24 P24_c01.jpg scan_box=1347,1959,1467,2033 size=700x432
2026-12-02 11:52:59 UTC  CROP  P18 P18_c03.jpg scan_box=580,1878,703,1969 size=700x518 on=G04
2026-12-02 11:52:59 UTC  CROP  P18 P18_c04.jpg scan_box=1095,1878,1370,1975 size=700x247 on=G04
2026-12-02 11:53:57 UTC  READINGS  places=19 letters=38 seen_sha256=258dbd36f5395e487c428ed67037ee6dcd851e40201cb22ec59c34831c48fdfa
2026-12-02 11:56:35 UTC  APPLY  places=19 changed=9 page_sha256=9e5fe677eeffb38fac5b95cc9247ad2107dbe030b0cb019244ceda257e38aca9 answers_sha256=b07eab6770c7b96346ef30b942f7b858a257508334ccc2904489a5bad10db16f unknown_commands=0
2026-12-02 11:56:35 UTC  DONE  all conditions hold
2026-12-02 12:03:52 UTC  DONE  all conditions hold
```
