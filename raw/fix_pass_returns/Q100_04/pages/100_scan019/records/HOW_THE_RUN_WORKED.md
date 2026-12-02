# How the run worked: Q100_04_100_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_04_100_019

Page: cote 100, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 10:00:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 11 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:34:02 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=32
2026-12-02 09:35:54 UTC  CROP  P01 P01_c01.jpg scan_box=248,29,640,99 size=700x125
2026-12-02 09:35:54 UTC  CROP  P02 P02_c01.jpg scan_box=789,67,958,153 size=700x356
2026-12-02 09:35:54 UTC  CROP  P03 P03_c01.jpg scan_box=1003,71,1373,164 size=700x176
2026-12-02 09:35:55 UTC  CROP  P04 P04_c01.jpg scan_box=410,162,754,246 size=700x171
2026-12-02 09:35:55 UTC  CROP  P05 P05_c01.jpg scan_box=1241,149,1465,225 size=700x238
2026-12-02 09:35:55 UTC  CROP  P07 P07_c01.jpg scan_box=983,218,1452,286 size=700x101
2026-12-02 09:35:55 UTC  CROP  P09 P09_c01.jpg scan_box=702,343,820,416 size=700x433
2026-12-02 09:35:55 UTC  CROP  P10 P10_c01.jpg scan_box=786,286,975,374 size=700x326
2026-12-02 09:35:55 UTC  CROP  P11 P11_c01.jpg scan_box=906,384,1436,484 size=700x132
2026-12-02 09:35:55 UTC  CROP  P12 P12_c01.jpg scan_box=347,534,616,601 size=700x174
2026-12-02 09:35:56 UTC  CROP  P13 P13_c01.jpg scan_box=783,519,874,613 size=678x700
2026-12-02 09:35:56 UTC  CROP  P17 P17_c01.jpg scan_box=914,600,1258,700 size=700x203
2026-12-02 09:35:56 UTC  CROP  P17 P17_c02.jpg scan_box=1322,553,1618,647 size=700x222
2026-12-02 09:35:56 UTC  CROP  P18 P18_c01.jpg scan_box=312,758,422,853 size=700x605
2026-12-02 09:35:56 UTC  CROP  P19 P19_c01.jpg scan_box=1390,641,1541,718 size=700x357 on=G03
2026-12-02 09:35:57 UTC  CROP  P22 P22_c01.jpg scan_box=1346,809,1723,893 size=700x156
2026-12-02 09:35:57 UTC  CROP  P23 P23_c01.jpg scan_box=795,973,1051,1053 size=700x219
2026-12-02 09:35:57 UTC  CROP  P24 P24_c01.jpg scan_box=748,1015,1000,1106 size=700x253
2026-12-02 09:35:57 UTC  CROP  P25 P25_c01.jpg scan_box=388,1155,494,1220 size=700x429 on=G04
2026-12-02 09:35:57 UTC  CROP  P26 P26_c01.jpg scan_box=665,1128,842,1202 size=700x293
2026-12-02 09:35:58 UTC  CROP  P28 P28_c01.jpg scan_box=978,1109,1550,1217 size=700x132
2026-12-02 09:35:58 UTC  CROP  P30 P30_c01.jpg scan_box=301,1370,675,1473 size=700x193
2026-12-02 09:35:58 UTC  CROP  P31 P31_c01.jpg scan_box=705,1340,806,1412 size=700x499
2026-12-02 09:35:58 UTC  CROP  P32 P32_c01.jpg scan_box=1181,1274,1276,1344 size=700x516
2026-12-02 09:35:58 UTC  CROP  P33 P33_c01.jpg scan_box=20,20,196,164 size=700x573
2026-12-02 09:37:12 UTC  CROP  P22 P22_c02.jpg scan_box=315,1015,613,1108 size=700x218
2026-12-02 09:37:12 UTC  CROP  P25 P25_c02.jpg scan_box=385,1182,665,1243 size=700x152 on=G04
2026-12-02 09:37:12 UTC  CROP  P03 P03_c02.jpg scan_box=1197,79,1324,157 size=700x430
2026-12-02 09:38:55 UTC  READINGS  places=25 letters=48 seen_sha256=183601be959626385fb71d7c32922871515c2f393367613a9568728190789988
2026-12-02 09:42:59 UTC  APPLY  places=25 changed=12 page_sha256=3475cbbcaa2ba98c89a47cb095dbc23842652223ad7af78611a90965ceffc8f5 answers_sha256=a9a58cbc326592580ce11198130c643ee49da3492e27f4a37d02435228238533 unknown_commands=0
2026-12-02 09:42:59 UTC  DONE  all conditions hold
2026-12-02 09:57:33 UTC  DONE  all conditions hold
2026-12-02 10:00:45 UTC  DONE  all conditions hold
```
