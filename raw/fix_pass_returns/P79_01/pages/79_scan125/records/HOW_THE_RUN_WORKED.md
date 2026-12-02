# How the run worked: P79_01_79_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_01_79_125

Page: cote 79, scan 125. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:03:07 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=20
2026-12-02 08:04:15 UTC  CROP  P01 P01_c01.jpg scan_box=875,16,1219,145 size=700x262
2026-12-02 08:04:15 UTC  CROP  P01 P01_c02.jpg scan_box=1198,12,1643,100 size=700x138
2026-12-02 08:04:15 UTC  CROP  P02 P02_c01.jpg scan_box=704,160,804,224 size=700x448
2026-12-02 08:04:15 UTC  CROP  P03 P03_c01.jpg scan_box=1378,137,1489,214 size=700x486
2026-12-02 08:04:15 UTC  CROP  P07 P07_c01.jpg scan_box=378,498,767,646 size=700x266
2026-12-02 08:04:15 UTC  CROP  P07 P07_c02.jpg scan_box=764,487,938,598 size=700x447
2026-12-02 08:04:16 UTC  CROP  P08 P08_c01.jpg scan_box=521,622,786,722 size=700x264
2026-12-02 08:04:16 UTC  CROP  P08 P08_c02.jpg scan_box=973,612,1258,702 size=700x221
2026-12-02 08:04:16 UTC  CROP  P09 P09_c01.jpg scan_box=645,817,953,982 size=700x375
2026-12-02 08:04:16 UTC  CROP  P09 P09_c02.jpg scan_box=1163,796,1491,899 size=700x220
2026-12-02 08:04:16 UTC  CROP  P10 P10_c01.jpg scan_box=782,1008,981,1102 size=700x331
2026-12-02 08:04:16 UTC  CROP  P10 P10_c02.jpg scan_box=1318,983,1650,1078 size=700x200
2026-12-02 08:04:16 UTC  CROP  P11 P11_c01.jpg scan_box=966,1093,1290,1204 size=700x240
2026-12-02 08:04:17 UTC  CROP  P12 P12_c01.jpg scan_box=1419,1059,1649,1166 size=700x326
2026-12-02 08:04:17 UTC  CROP  P13 P13_c01.jpg scan_box=652,1318,1136,1448 size=700x188
2026-12-02 08:04:17 UTC  CROP  P14 P14_c01.jpg scan_box=783,1558,912,1651 size=700x505 on=G04
2026-12-02 08:04:17 UTC  CROP  P15 P15_c01.jpg scan_box=222,1691,560,1788 size=700x201 on=G04
2026-12-02 08:04:17 UTC  CROP  P16 P16_c01.jpg scan_box=926,1648,1084,1722 size=700x328 on=G04
2026-12-02 08:04:17 UTC  CROP  P17 P17_c01.jpg scan_box=203,1784,361,1875 size=700x403
2026-12-02 08:04:17 UTC  CROP  P18 P18_c01.jpg scan_box=1433,1738,1643,1809 size=700x237
2026-12-02 08:04:17 UTC  CROP  P20 P20_c01.jpg scan_box=402,2012,893,2145 size=700x190
2026-12-02 08:04:18 UTC  CROP  P20 P20_c02.jpg scan_box=580,2080,1051,2219 size=700x207
2026-12-02 08:04:18 UTC  CROP  P20 P20_c03.jpg scan_box=1224,2233,1609,2300 size=700x122
2026-12-02 08:04:18 UTC  CROP  P20 P20_c04.jpg scan_box=1040,2290,1352,2345 size=700x123
2026-12-02 08:04:18 UTC  CROP  P21 P21_c01.jpg scan_box=18,2155,213,2299 size=700x517 on=G05
2026-12-02 08:06:10 UTC  READINGS  places=18 letters=35 seen_sha256=52d439c237999d50fb183cd337a75053054d77841bd1268df6e435fe386790ed
2026-12-02 08:08:18 UTC  APPLY  places=18 changed=5 page_sha256=14487cb21e5c2a33341906adf4cd52c562e18fd1b1b1417ba7598b918717ca6a answers_sha256=3afe4a0cace0d01c413b59a437a9de8a2b96dac113dc85abe65f8094193676f0 unknown_commands=0
2026-12-02 08:08:18 UTC  DONE  all conditions hold
2026-12-02 08:32:06 UTC  DONE  all conditions hold
```
