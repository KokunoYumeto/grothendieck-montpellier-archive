# How the run worked: Q31_02_31_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_02_31_059

Page: cote 31, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:23:25 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=29
2026-12-02 11:25:15 UTC  CROP  P02 P02_c01.jpg scan_box=629,271,755,324 size=700x294
2026-12-02 11:25:15 UTC  CROP  P05 P05_c01.jpg scan_box=811,332,1229,439 size=700x179
2026-12-02 11:25:16 UTC  CROP  P06 P06_c01.jpg scan_box=260,452,712,534 size=700x127
2026-12-02 11:25:17 UTC  CROP  P08 P08_c01.jpg scan_box=287,528,601,632 size=700x232
2026-12-02 11:25:17 UTC  CROP  P09 P09_c01.jpg scan_box=1005,546,1176,630 size=700x344
2026-12-02 11:25:17 UTC  CROP  P10 P10_c01.jpg scan_box=1238,557,1352,633 size=700x467
2026-12-02 11:25:18 UTC  CROP  P14 P14_c01.jpg scan_box=1179,754,1284,819 size=700x433
2026-12-02 11:25:18 UTC  CROP  P15 P15_c01.jpg scan_box=548,853,780,938 size=700x256
2026-12-02 11:25:19 UTC  CROP  P16 P16_c01.jpg scan_box=290,1109,377,1169 size=700x483
2026-12-02 11:25:19 UTC  CROP  P18 P18_c01.jpg scan_box=615,1284,718,1346 size=700x421
2026-12-02 11:25:20 UTC  CROP  P19 P19_c01.jpg scan_box=1328,1336,1655,1414 size=700x167 on=G02
2026-12-02 11:25:20 UTC  CROP  P20 P20_c01.jpg scan_box=634,1484,757,1559 size=700x427
2026-12-02 11:25:21 UTC  CROP  P21 P21_c01.jpg scan_box=678,1581,968,1653 size=700x174
2026-12-02 11:25:21 UTC  CROP  P23 P23_c01.jpg scan_box=1333,1517,1634,1634 size=700x272
2026-12-02 11:25:22 UTC  CROP  P24 P24_c01.jpg scan_box=56,1630,567,1844 size=700x293 on=page.jpg
2026-12-02 11:25:22 UTC  CROP  P26 P26_c01.jpg scan_box=825,2010,948,2075 size=700x370
2026-12-02 11:25:22 UTC  CROP  P27 P27_c01.jpg scan_box=1444,1998,1579,2057 size=700x306
2026-12-02 11:25:23 UTC  CROP  P28 P28_c01.jpg scan_box=877,2080,1193,2155 size=700x166
2026-12-02 11:26:43 UTC  READINGS  places=18 letters=36 seen_sha256=15f9a31547109f901a869526f8391ba698dbe34aef7d645f4ec131012dd55afc
2026-12-02 11:29:19 UTC  APPLY  places=18 changed=3 page_sha256=d2565421b64741c2f27ed74e0485f490e142d50007a5571340b0c75b0592d2e7 answers_sha256=b25f1d3ec0ec5d9611090f4619373415afabdcf8d56f31801b877742f4b80ed8 unknown_commands=0
2026-12-02 11:29:19 UTC  DONE  all conditions hold
2026-12-02 12:05:30 UTC  DONE  all conditions hold
```
