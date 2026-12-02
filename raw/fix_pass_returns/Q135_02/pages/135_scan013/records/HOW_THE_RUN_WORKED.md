# How the run worked: Q135_02_135_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_02_135_013

Page: cote 135, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:18:14 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=26
2026-12-02 09:19:30 UTC  CROP  P01 P01_c01.jpg scan_box=267,194,504,266 size=700x213
2026-12-02 09:19:30 UTC  CROP  P03 P03_c01.jpg scan_box=907,233,1223,312 size=700x175
2026-12-02 09:19:30 UTC  CROP  P04 P04_c01.jpg scan_box=819,441,1210,526 size=700x152
2026-12-02 09:19:31 UTC  CROP  P05 P05_c01.jpg scan_box=263,616,479,712 size=700x311
2026-12-02 09:19:31 UTC  CROP  P06 P06_c01.jpg scan_box=1182,734,1625,832 size=700x155
2026-12-02 09:19:31 UTC  CROP  P07 P07_c01.jpg scan_box=262,824,865,898 size=700x86
2026-12-02 09:19:31 UTC  CROP  P11 P11_c01.jpg scan_box=1161,1023,1397,1096 size=700x217
2026-12-02 09:19:31 UTC  CROP  P12 P12_c01.jpg scan_box=288,1199,679,1278 size=700x141
2026-12-02 09:19:31 UTC  CROP  P15 P15_c01.jpg scan_box=521,1481,616,1573 size=700x678
2026-12-02 09:19:31 UTC  CROP  P16 P16_c01.jpg scan_box=323,1646,485,1732 size=700x372
2026-12-02 09:19:32 UTC  CROP  P18 P18_c01.jpg scan_box=841,1638,1117,1720 size=700x208
2026-12-02 09:19:32 UTC  CROP  P19 P19_c01.jpg scan_box=1040,1709,1345,1778 size=700x158
2026-12-02 09:19:32 UTC  CROP  P21 P21_c01.jpg scan_box=1058,1793,1152,1873 size=700x596
2026-12-02 09:19:32 UTC  CROP  P21 P21_c02.jpg scan_box=1145,1750,1350,1881 size=700x447
2026-12-02 09:19:32 UTC  CROP  P22 P22_c01.jpg scan_box=478,1883,560,1970 size=660x700
2026-12-02 09:19:32 UTC  CROP  P24 P24_c01.jpg scan_box=1530,2011,1611,2099 size=644x700
2026-12-02 09:19:32 UTC  CROP  P25 P25_c01.jpg scan_box=1151,2101,1349,2169 size=700x240
2026-12-02 09:19:33 UTC  CROP  P25 P25_c02.jpg scan_box=1365,2104,1600,2177 size=700x217
2026-12-02 09:19:33 UTC  CROP  X01 X01_c01.jpg scan_box=766,1900,862,1969 size=700x503 on=G04
2026-12-02 09:20:43 UTC  READINGS  places=20 letters=40 seen_sha256=879c0c06af1392ef74316c6809f86774a37ae07a4d0cb2c06876f5115b068c2e
2026-12-02 09:21:28 UTC  CROP  P02 P02_c01.jpg scan_box=1206,210,1308,264 size=700x371
2026-12-02 09:21:28 UTC  CROP  P03 P03_c02.jpg scan_box=1229,241,1615,311 size=700x127
2026-12-02 09:21:28 UTC  CROP  X02 X02_c01.jpg scan_box=618,694,737,762 size=700x400 on=G02
2026-12-02 09:21:28 UTC  CROP  X03 X03_c01.jpg scan_box=1134,1018,1398,1099 size=700x215 on=G03
2026-12-02 09:23:11 UTC  APPLY  places=20 changed=9 page_sha256=d732ac4414e7fd244a4bc232d4b27d8e9058850d8da614c2cb4c70a2fbdf1067 answers_sha256=84ecce4639e08224878ed44092add5087488d032fe35a34a4d70a0820105bd76 unknown_commands=0
2026-12-02 09:23:12 UTC  DONE  all conditions hold
2026-12-02 09:40:40 UTC  DONE  all conditions hold
2026-12-02 09:42:16 UTC  DONE  all conditions hold
```
