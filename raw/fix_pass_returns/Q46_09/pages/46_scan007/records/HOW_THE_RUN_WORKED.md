# How the run worked: Q46_09_46_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_09_46_007

Page: cote 46, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:03:45 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=20
2026-12-03 15:04:39 UTC  CROP  P01 P01_c01.jpg scan_box=1297,93,1749,160 size=700x104
2026-12-03 15:04:39 UTC  CROP  P03 P03_c01.jpg scan_box=1400,445,1633,534 size=700x267 on=G02
2026-12-03 15:04:39 UTC  CROP  P05 P05_c01.jpg scan_box=789,584,907,658 size=700x439
2026-12-03 15:04:39 UTC  CROP  P06 P06_c01.jpg scan_box=1240,625,1429,716 size=700x337
2026-12-03 15:04:39 UTC  CROP  P07 P07_c01.jpg scan_box=798,761,1110,848 size=700x195
2026-12-03 15:04:40 UTC  CROP  P09 P09_c01.jpg scan_box=847,841,1031,899 size=700x221
2026-12-03 15:04:40 UTC  CROP  P10 P10_c01.jpg scan_box=1535,1098,1734,1165 size=700x236
2026-12-03 15:04:40 UTC  CROP  P11 P11_c01.jpg scan_box=391,1334,624,1446 size=700x336
2026-12-03 15:04:40 UTC  CROP  P12 P12_c01.jpg scan_box=1196,1403,1638,1502 size=700x157
2026-12-03 15:04:40 UTC  CROP  P14 P14_c01.jpg scan_box=1442,1552,1593,1680 size=700x593
2026-12-03 15:04:41 UTC  CROP  P15 P15_c01.jpg scan_box=859,1610,1084,1741 size=700x408
2026-12-03 15:04:41 UTC  CROP  P17 P17_c01.jpg scan_box=615,1767,1078,1939 size=700x260
2026-12-03 15:04:41 UTC  CROP  P18 P18_c01.jpg scan_box=1454,1731,1548,1803 size=700x536
2026-12-03 15:04:41 UTC  CROP  P19 P19_c01.jpg scan_box=670,1912,1028,1992 size=700x156
2026-12-03 15:04:42 UTC  CROP  P20 P20_c01.jpg scan_box=262,2093,411,2177 size=700x395
2026-12-03 15:06:02 UTC  READINGS  places=14 letters=26 seen_sha256=4c5957d786ffbfe7794eef8934d293aeb1ef0ab83f1fffa8b5a2e3cef2dc42a7
2026-12-03 15:08:02 UTC  CROP  P06 P06_c02.jpg scan_box=1505,591,1747,692 size=700x292
2026-12-03 15:08:02 UTC  CROP  X02 X02_c01.jpg scan_box=1406,446,1633,577 size=700x404 on=G02
2026-12-03 15:08:02 UTC  CROP  X01 X01_c01.jpg scan_box=676,316,1345,413 size=700x101 on=page.jpg
2026-12-03 15:08:02 UTC  CROP  X03 X03_c01.jpg scan_box=244,898,462,995 size=700x311 on=G02
2026-12-03 15:08:02 UTC  CROP  X04 X04_c01.jpg scan_box=1454,1557,1603,1710 size=682x700 on=G04
2026-12-03 15:09:30 UTC  APPLY  places=14 changed=15 page_sha256=5414c9b21b484caf529a62339aa014ee661e63a2dd05891f09cfb90016b5613c answers_sha256=8b52400c59b7645d2015f049bd1a0b95985c9a8816a37091b0b480dec2f7f806 unknown_commands=0
2026-12-03 15:09:30 UTC  DONE  all conditions hold
```
