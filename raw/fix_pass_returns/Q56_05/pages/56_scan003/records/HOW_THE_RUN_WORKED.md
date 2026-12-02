# How the run worked: Q56_05_56_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_05_56_003

Page: cote 56, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 19:07:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 18:45:48 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=22
2026-12-02 18:46:59 UTC  CROP  P03 P03_c01.jpg scan_box=837,400,975,466 size=700x335
2026-12-02 18:46:59 UTC  CROP  P04 P04_c01.jpg scan_box=1138,401,1294,479 size=700x350
2026-12-02 18:47:00 UTC  CROP  P05 P05_c01.jpg scan_box=150,648,559,711 size=700x108
2026-12-02 18:47:01 UTC  CROP  P06 P06_c01.jpg scan_box=238,711,453,799 size=700x287
2026-12-02 18:47:01 UTC  CROP  P07 P07_c01.jpg scan_box=181,812,585,908 size=700x166
2026-12-02 18:47:02 UTC  CROP  P08 P08_c01.jpg scan_box=858,814,1060,896 size=700x284
2026-12-02 18:47:02 UTC  CROP  P09 P09_c01.jpg scan_box=340,1006,772,1099 size=700x151
2026-12-02 18:47:03 UTC  CROP  P09 P09_c02.jpg scan_box=761,1001,1268,1093 size=700x127
2026-12-02 18:47:04 UTC  CROP  P09 P09_c03.jpg scan_box=1233,996,1496,1086 size=700x240
2026-12-02 18:47:05 UTC  CROP  P10 P10_c01.jpg scan_box=1234,1090,1572,1171 size=700x168
2026-12-02 18:47:05 UTC  CROP  P13 P13_c01.jpg scan_box=1123,1204,1364,1259 size=700x160
2026-12-02 18:47:06 UTC  CROP  P14 P14_c01.jpg scan_box=266,1339,569,1399 size=700x139
2026-12-02 18:47:07 UTC  CROP  P15 P15_c01.jpg scan_box=324,1424,593,1515 size=700x237
2026-12-02 18:47:07 UTC  CROP  P15 P15_c02.jpg scan_box=731,1405,1274,1490 size=700x110
2026-12-02 18:47:08 UTC  CROP  P17 P17_c01.jpg scan_box=1079,1598,1628,1687 size=700x113
2026-12-02 18:47:08 UTC  CROP  P18 P18_c01.jpg scan_box=1040,1718,1191,1787 size=700x320
2026-12-02 18:47:09 UTC  CROP  P20 P20_c01.jpg scan_box=543,1814,955,1924 size=700x187
2026-12-02 18:47:09 UTC  CROP  P21 P21_c01.jpg scan_box=1192,1889,1618,1961 size=700x118
2026-12-02 18:47:10 UTC  CROP  P22 P22_c01.jpg scan_box=465,1993,802,2039 size=700x96
2026-12-02 18:47:11 UTC  CROP  P23 P23_c01.jpg scan_box=19,7,359,400 size=606x700 on=page.jpg
2026-12-02 18:48:14 UTC  READINGS  places=17 letters=33 seen_sha256=9ced8d1297850cfc505b2e5e3a5725d3db8cc3de6bc151716b499fa445cdcde1
2026-12-02 18:49:43 UTC  CROP  P05 P05_c02.jpg scan_box=95,541,202,675 size=559x700 on=page.jpg
2026-12-02 18:49:44 UTC  CROP  P10 P10_c02.jpg scan_box=142,1174,892,1268 size=700x88 on=G03
2026-12-02 18:52:42 UTC  APPLY  places=17 changed=6 page_sha256=09658f717a47187862cfac7e8e773f01348d3e07a61733f6a34722e69cb9dbd0 answers_sha256=c7cf29767c0554ad0226ef97008c5d91ee7d56e3cabd809b29d055ed3531042a unknown_commands=0
2026-12-02 18:52:43 UTC  DONE  all conditions hold
2026-12-02 19:07:36 UTC  DONE  all conditions hold
```
