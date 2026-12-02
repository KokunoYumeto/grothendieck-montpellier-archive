# How the run worked: Q138_10_138_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_10_138_060

Page: cote 138, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:49:57 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=10
2026-12-02 12:51:30 UTC  CROP  P01 P01_c01.jpg scan_box=283,525,1202,705 size=700x137
2026-12-02 12:51:31 UTC  CROP  P01 P01_c02.jpg scan_box=610,1062,1145,1152 size=700x118
2026-12-02 12:51:31 UTC  CROP  P02 P02_c01.jpg scan_box=759,1440,1438,1575 size=700x139
2026-12-02 12:51:31 UTC  CROP  P04 P04_c01.jpg scan_box=387,1661,744,1749 size=700x173
2026-12-02 12:51:31 UTC  CROP  P04 P04_c02.jpg scan_box=937,1643,1444,1782 size=700x192
2026-12-02 12:51:31 UTC  CROP  P05 P05_c01.jpg scan_box=309,1816,395,1912 size=627x700
2026-12-02 12:51:32 UTC  CROP  P07 P07_c01.jpg scan_box=1074,1922,1479,2063 size=700x244
2026-12-02 12:51:32 UTC  CROP  P08 P08_c01.jpg scan_box=897,2053,1197,2142 size=700x208
2026-12-02 12:51:32 UTC  CROP  P10 P10_c01.jpg scan_box=962,2251,1111,2332 size=700x381
2026-12-02 12:53:04 UTC  CROP  P01 P01_c03.jpg scan_box=757,1282,1123,1403 size=700x231
2026-12-02 12:53:04 UTC  CROP  X01 X01_c01.jpg scan_box=570,2156,643,2230 size=691x700 on=G03
2026-12-02 12:53:56 UTC  READINGS  places=7 letters=14 seen_sha256=cc95f64c8d290c9d5e51c5eab6d51217118d0e6fa5d54ecdd941b96015775e2e
2026-12-02 12:56:16 UTC  CROP  P01 P01_c04.jpg scan_box=312,229,757,437 size=700x327
2026-12-02 12:58:24 UTC  APPLY  places=7 changed=6 page_sha256=1dcc733f651a217dc5f1d018b8f18e64e8a20a3063c6ca245f55198eef78d760 answers_sha256=0340545e54a1e1597f679300992982dfd4d107bc2a18e2ce18ccba8addb3fe2e unknown_commands=0
2026-12-02 12:58:24 UTC  DONE  all conditions hold
2026-12-02 13:23:43 UTC  APPLY  places=7 changed=6 page_sha256=1dcc733f651a217dc5f1d018b8f18e64e8a20a3063c6ca245f55198eef78d760 answers_sha256=f8913c07bf26cf5303de777fda86cb46e152234d4901e09cfdf73ca9cfcd943b unknown_commands=0
2026-12-02 13:23:43 UTC  DONE  all conditions hold
2026-12-02 13:25:21 UTC  DONE  all conditions hold
2026-12-02 13:26:28 UTC  DONE  all conditions hold
```
