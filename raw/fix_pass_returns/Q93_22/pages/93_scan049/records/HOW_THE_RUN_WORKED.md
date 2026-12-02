# How the run worked: Q93_22_93_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_22_93_049

Page: cote 93, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 13:42:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:07:35 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=21
2026-12-02 13:09:09 UTC  CROP  P01 P01_c01.jpg scan_box=444,169,706,240 size=700x190
2026-12-02 13:09:09 UTC  CROP  P03 P03_c01.jpg scan_box=830,246,995,333 size=700x369
2026-12-02 13:09:09 UTC  CROP  P04 P04_c01.jpg scan_box=250,308,454,394 size=700x295
2026-12-02 13:09:09 UTC  CROP  P07 P07_c01.jpg scan_box=469,646,763,732 size=700x205
2026-12-02 13:09:10 UTC  CROP  P08 P08_c01.jpg scan_box=977,752,1163,811 size=700x222
2026-12-02 13:09:10 UTC  CROP  P10 P10_c01.jpg scan_box=251,894,484,948 size=700x162
2026-12-02 13:09:10 UTC  CROP  P12 P12_c01.jpg scan_box=880,1109,1246,1160 size=700x98
2026-12-02 13:09:10 UTC  CROP  P13 P13_c01.jpg scan_box=245,1317,747,1377 size=700x84
2026-12-02 13:09:10 UTC  CROP  P13 P13_c02.jpg scan_box=933,1231,1324,1273 size=700x75
2026-12-02 13:09:11 UTC  CROP  P14 P14_c01.jpg scan_box=1328,1318,1547,1372 size=700x173
2026-12-02 13:09:11 UTC  CROP  P16 P16_c01.jpg scan_box=1176,1502,1657,1650 size=700x215 on=page.jpg
2026-12-02 13:09:11 UTC  CROP  P17 P17_c01.jpg scan_box=428,1669,864,1727 size=700x93
2026-12-02 13:09:11 UTC  CROP  P19 P19_c01.jpg scan_box=1406,1748,1630,1805 size=700x178
2026-12-02 13:09:12 UTC  CROP  P20 P20_c01.jpg scan_box=1144,1955,1235,2016 size=700x469
2026-12-02 13:09:12 UTC  CROP  P22 P22_c01.jpg scan_box=75,1612,219,1733 size=700x588 on=page.jpg
2026-12-02 13:11:15 UTC  READINGS  places=15 letters=25 seen_sha256=2a82eec9d3a7bdb1b8f88ed71de67d110b2723a178334a2b80a71ded406e84c6
2026-12-02 13:13:41 UTC  CROP  P16 P16_c02.jpg scan_box=1505,1559,1649,1612 size=700x258 on=page.jpg
2026-12-02 13:13:41 UTC  CROP  X01 X01_c01.jpg scan_box=502,1742,1031,1796 size=700x71 on=G06
2026-12-02 13:13:41 UTC  CROP  X02 X02_c01.jpg scan_box=971,1813,1419,1865 size=700x81 on=G06
2026-12-02 13:15:53 UTC  APPLY  places=15 changed=12 page_sha256=f8dcd65afb5260d08f28e7b8a22e52f0b1521c3ce4ece1590e5083a0fdf015fe answers_sha256=dc1ac548256e93332c8c337bf14903dcfe142540ddd6b7137086110d6aabcd41 unknown_commands=0
2026-12-02 13:15:54 UTC  DONE  all conditions hold
2026-12-02 13:42:24 UTC  DONE  all conditions hold
```
