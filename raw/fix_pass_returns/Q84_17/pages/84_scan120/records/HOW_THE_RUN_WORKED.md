# How the run worked: Q84_17_84_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_17_84_120

Page: cote 84, scan 120. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:28:56 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=32
2026-12-02 11:30:38 UTC  CROP  P02 P02_c01.jpg scan_box=1271,62,1508,140 size=700x230
2026-12-02 11:30:38 UTC  CROP  P05 P05_c01.jpg scan_box=1148,313,1537,396 size=700x149
2026-12-02 11:30:38 UTC  CROP  P06 P06_c01.jpg scan_box=710,423,975,525 size=700x269
2026-12-02 11:30:38 UTC  CROP  P07 P07_c01.jpg scan_box=337,583,650,695 size=700x250
2026-12-02 11:30:38 UTC  CROP  P08 P08_c01.jpg scan_box=1122,638,1234,721 size=700x519
2026-12-02 11:30:39 UTC  CROP  P10 P10_c01.jpg scan_box=236,809,598,891 size=700x159 on=G03
2026-12-02 11:30:39 UTC  CROP  P12 P12_c01.jpg scan_box=1230,700,1657,812 size=700x184
2026-12-02 11:30:39 UTC  CROP  P12 P12_c02.jpg scan_box=127,837,938,982 size=700x125
2026-12-02 11:30:39 UTC  CROP  P13 P13_c01.jpg scan_box=480,899,576,970 size=700x518
2026-12-02 11:30:39 UTC  CROP  P15 P15_c01.jpg scan_box=732,1151,826,1234 size=700x618
2026-12-02 11:30:39 UTC  CROP  P16 P16_c01.jpg scan_box=477,1371,833,1508 size=700x269
2026-12-02 11:30:39 UTC  CROP  P18 P18_c01.jpg scan_box=1088,1294,1570,1453 size=700x231
2026-12-02 11:30:40 UTC  CROP  P19 P19_c01.jpg scan_box=845,1501,924,1585 size=658x700
2026-12-02 11:30:40 UTC  CROP  P20 P20_c01.jpg scan_box=396,1624,673,1720 size=700x243
2026-12-02 11:30:40 UTC  CROP  P21 P21_c01.jpg scan_box=925,1567,1265,1670 size=700x212
2026-12-02 11:30:40 UTC  CROP  P24 P24_c01.jpg scan_box=222,1937,338,2029 size=700x555
2026-12-02 11:30:40 UTC  CROP  P25 P25_c01.jpg scan_box=784,2004,938,2101 size=700x441
2026-12-02 11:30:40 UTC  CROP  P26 P26_c01.jpg scan_box=1233,1989,1627,2065 size=700x135
2026-12-02 11:30:40 UTC  CROP  P27 P27_c01.jpg scan_box=216,2155,305,2237 size=700x645
2026-12-02 11:30:41 UTC  CROP  P29 P29_c01.jpg scan_box=614,2104,867,2255 size=700x418
2026-12-02 11:30:41 UTC  CROP  P30 P30_c01.jpg scan_box=1067,2052,1412,2188 size=700x276
2026-12-02 11:30:41 UTC  CROP  P31 P31_c01.jpg scan_box=648,2261,773,2342 size=700x454
2026-12-02 11:30:41 UTC  CROP  P32 P32_c01.jpg scan_box=1376,2244,1601,2320 size=700x236
2026-12-02 11:32:11 UTC  READINGS  places=22 letters=40 seen_sha256=f40b4cf3e6c6b790f51c57b37f87c01b55f9c25942634250685ee1ef2c01b846
2026-12-02 11:35:01 UTC  APPLY  places=22 changed=11 page_sha256=f387e0c1306fd1093a580aee548e7ff3a5362492e571ecea89639f4caa711b75 answers_sha256=12837e101180577168a0f2e06bd4e8ed7e97f0c552f1665fb16b656c37f6facb unknown_commands=0
2026-12-02 11:35:01 UTC  DONE  all conditions hold
2026-12-02 11:58:45 UTC  CROP  P12 P12_c03.jpg scan_box=121,838,551,980 size=700x231
2026-12-02 11:58:45 UTC  CROP  P12 P12_c04.jpg scan_box=522,837,937,912 size=700x127
2026-12-02 11:59:20 UTC  APPLY  places=22 changed=11 page_sha256=f387e0c1306fd1093a580aee548e7ff3a5362492e571ecea89639f4caa711b75 answers_sha256=31600c18b2eb6cf06a091d9cdf8d42d5ac781217944c66387b7096511db4575a unknown_commands=0
2026-12-02 11:59:20 UTC  DONE  all conditions hold
2026-12-02 12:00:09 UTC  DONE  all conditions hold
```
