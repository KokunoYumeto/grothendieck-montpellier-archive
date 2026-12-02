# How the run worked: Q84_08_84_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_08_84_094

Page: cote 84, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:48 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=29
2026-12-02 11:37:07 UTC  CROP  P01 P01_c01.jpg scan_box=686,55,1024,150 size=700x197
2026-12-02 11:37:07 UTC  CROP  P03 P03_c01.jpg scan_box=1347,146,1428,226 size=700x691
2026-12-02 11:37:07 UTC  CROP  P04 P04_c01.jpg scan_box=576,241,855,336 size=700x238
2026-12-02 11:37:07 UTC  CROP  P05 P05_c01.jpg scan_box=800,328,1236,423 size=700x153
2026-12-02 11:37:07 UTC  CROP  P06 P06_c01.jpg scan_box=692,458,865,642 size=658x700
2026-12-02 11:37:07 UTC  CROP  P08 P08_c01.jpg scan_box=1084,647,1365,749 size=700x254
2026-12-02 11:37:08 UTC  CROP  P10 P10_c01.jpg scan_box=449,779,877,1007 size=700x373
2026-12-02 11:37:08 UTC  CROP  P13 P13_c01.jpg scan_box=514,1007,886,1121 size=700x215
2026-12-02 11:37:08 UTC  CROP  P13 P13_c02.jpg scan_box=1010,965,1473,1094 size=700x195
2026-12-02 11:37:08 UTC  CROP  P16 P16_c01.jpg scan_box=928,1155,1320,1261 size=700x189
2026-12-02 11:37:08 UTC  CROP  P18 P18_c01.jpg scan_box=599,1411,804,1575 size=700x560
2026-12-02 11:37:08 UTC  CROP  P18 P18_c02.jpg scan_box=832,1382,1167,1543 size=700x336
2026-12-02 11:37:09 UTC  CROP  P19 P19_c01.jpg scan_box=195,1556,596,1635 size=700x138
2026-12-02 11:37:09 UTC  CROP  P22 P22_c01.jpg scan_box=626,1772,846,1881 size=700x347
2026-12-02 11:37:09 UTC  CROP  P22 P22_c02.jpg scan_box=988,1729,1361,1924 size=700x366
2026-12-02 11:37:09 UTC  CROP  P26 P26_c01.jpg scan_box=240,2221,450,2282 size=700x203
2026-12-02 11:37:09 UTC  CROP  P27 P27_c01.jpg scan_box=887,2136,1214,2252 size=700x248
2026-12-02 11:37:10 UTC  CROP  P28 P28_c01.jpg scan_box=452,2263,664,2339 size=700x251
2026-12-02 11:37:10 UTC  CROP  P29 P29_c01.jpg scan_box=766,2255,1087,2347 size=700x201
2026-12-02 11:38:19 UTC  CROP  P28 P28_c02.jpg scan_box=405,2244,776,2338 size=700x177
2026-12-02 11:38:20 UTC  CROP  P11 P11_c01.jpg scan_box=976,795,1090,886 size=700x559
2026-12-02 11:39:19 UTC  READINGS  places=19 letters=38 seen_sha256=2a95c08cfbc4f81c8244ae2e8381c8d043eba7acf5fd4ad5a5987b4e02c1ddb1
2026-12-02 11:44:12 UTC  APPLY  places=19 changed=7 page_sha256=845054c1b21aa18de15381e86d922d2674a2f09b897482ba502100a3571252c6 answers_sha256=37ecc643b0f29e99dfff22035eda9708dccc363b918eda124db305009107bf2c unknown_commands=0
2026-12-02 11:44:13 UTC  DONE  all conditions hold
2026-12-02 12:02:40 UTC  DONE  all conditions hold
2026-12-02 12:05:22 UTC  DONE  all conditions hold
```
