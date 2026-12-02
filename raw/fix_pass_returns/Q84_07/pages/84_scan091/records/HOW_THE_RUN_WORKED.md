# How the run worked: Q84_07_84_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_07_84_091

Page: cote 84, scan 91. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:48:33 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-02 12:49:50 UTC  CROP  P04 P04_c01.jpg scan_box=445,644,712,817 size=700x454
2026-12-02 12:49:50 UTC  CROP  P04 P04_c02.jpg scan_box=705,648,901,792 size=700x514
2026-12-02 12:49:51 UTC  CROP  P05 P05_c01.jpg scan_box=244,984,416,1051 size=700x273
2026-12-02 12:49:51 UTC  CROP  P06 P06_c01.jpg scan_box=969,997,1596,1116 size=700x133
2026-12-02 12:49:51 UTC  CROP  P07 P07_c01.jpg scan_box=566,1260,752,1375 size=700x433
2026-12-02 12:49:51 UTC  CROP  P07 P07_c02.jpg scan_box=1186,1254,1490,1355 size=700x233
2026-12-02 12:49:52 UTC  CROP  P07 P07_c03.jpg scan_box=601,1365,880,1472 size=700x268
2026-12-02 12:49:52 UTC  CROP  P08 P08_c01.jpg scan_box=1118,1487,1422,1573 size=700x198
2026-12-02 12:49:52 UTC  CROP  P11 P11_c01.jpg scan_box=828,1689,991,1744 size=700x236
2026-12-02 12:49:53 UTC  CROP  P12 P12_c01.jpg scan_box=525,1736,900,1977 size=700x450
2026-12-02 12:49:53 UTC  CROP  P13 P13_c01.jpg scan_box=242,1962,728,2041 size=700x114
2026-12-02 12:49:53 UTC  CROP  P14 P14_c01.jpg scan_box=232,2065,476,2158 size=700x267
2026-12-02 12:49:54 UTC  CROP  P16 P16_c01.jpg scan_box=748,2194,1032,2279 size=700x210
2026-12-02 12:49:54 UTC  CROP  P16 P16_c02.jpg scan_box=750,2266,1055,2342 size=700x174
2026-12-02 12:49:54 UTC  CROP  P16 P16_c03.jpg scan_box=1042,2259,1362,2341 size=700x179
2026-12-02 12:51:09 UTC  READINGS  places=10 letters=20 seen_sha256=d4958beb9ae597cf4161df4936691a0c2cce79eeb61a26c0be2313d8f09e3008
2026-12-02 12:52:22 UTC  CROP  P16 P16_c04.jpg scan_box=1329,2185,1528,2274 size=700x313
2026-12-02 12:55:13 UTC  APPLY  places=10 changed=1 page_sha256=13b236904b7c491a18a2db196761c57409541e8f3bfac1f1a24a1546b3225b93 answers_sha256=7510f7f849fa904920d678a991bfde71d57493282af3410faffc0fd552b98712 unknown_commands=0
2026-12-02 12:55:13 UTC  DONE  all conditions hold
2026-12-02 13:00:39 UTC  DONE  all conditions hold
```
