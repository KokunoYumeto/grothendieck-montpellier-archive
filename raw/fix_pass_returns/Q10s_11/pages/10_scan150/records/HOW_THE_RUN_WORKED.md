# How the run worked: Q10s_11_10_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_11_10_150

Page: cote 10, scan 150. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:39:05 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=20
2026-12-02 15:40:17 UTC  CROP  P05 P05_c01.jpg scan_box=959,233,1101,309 size=700x375
2026-12-02 15:40:17 UTC  CROP  P06 P06_c01.jpg scan_box=227,376,566,451 size=700x155
2026-12-02 15:40:17 UTC  CROP  P07 P07_c01.jpg scan_box=992,358,1365,464 size=700x199
2026-12-02 15:40:17 UTC  CROP  P08 P08_c01.jpg scan_box=571,439,857,533 size=700x230
2026-12-02 15:40:17 UTC  CROP  P11 P11_c01.jpg scan_box=709,724,1075,798 size=700x142
2026-12-02 15:40:17 UTC  CROP  P13 P13_c01.jpg scan_box=264,831,380,912 size=700x489
2026-12-02 15:40:18 UTC  CROP  P15 P15_c01.jpg scan_box=1072,1025,1771,1156 size=700x131 on=page.jpg
2026-12-02 15:40:18 UTC  CROP  P19 P19_c01.jpg scan_box=797,1503,1386,1608 size=700x125
2026-12-02 15:40:18 UTC  CROP  X01 X01_c01.jpg scan_box=1081,1375,1438,1465 size=700x176 on=G03
2026-12-02 15:40:18 UTC  CROP  P20 P20_c01.jpg scan_box=1013,1785,1780,2653 size=619x700 on=page.jpg
2026-12-02 15:40:19 UTC  CROP  P20 P20_c02.jpg scan_box=540,1789,1032,2653 size=399x700 on=page.jpg
2026-12-02 15:40:19 UTC  CROP  P21 P21_c01.jpg scan_box=90,2414,541,2581 size=700x259 on=page.jpg
2026-12-02 15:40:19 UTC  CROP  P23 P23_c01.jpg scan_box=31,2585,207,2716 size=700x521 on=page.jpg
2026-12-02 15:41:15 UTC  CROP  P08 P08_c02.jpg scan_box=576,437,872,542 size=700x248 on=G02
2026-12-02 15:41:15 UTC  CROP  P19 P19_c02.jpg scan_box=1256,1521,1376,1608 size=700x508
2026-12-02 15:41:16 UTC  CROP  P05 P05_c02.jpg scan_box=247,224,597,324 size=700x200
2026-12-02 15:42:24 UTC  READINGS  places=11 letters=12 seen_sha256=2595682f3fed84909d50d35c46aeae6bcc68e69c0ee7e5066751f0d83fbf67c8
2026-12-02 15:46:44 UTC  APPLY  places=11 changed=10 page_sha256=843aaa9cbeec5d1e9963b60637227f37f2684b9684a4fefb56a1f46be1e367ea answers_sha256=34927c8830edbba2126b020723d4a06282ff14b26dafbee812e77b0cf7ef7791 unknown_commands=0
2026-12-02 15:46:44 UTC  DONE  all conditions hold
```
