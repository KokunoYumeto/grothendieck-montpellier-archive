# How the run worked: P70_11_70_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_11_70_116

Page: cote 70, scan 116. Written by tools/done.py from out/progress.log, 2026-12-02 08:18:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: P13 (none (G02 x0.80)), P14 (none (G02 x0.80)).

## The log

```
2026-12-02 08:05:50 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=16
2026-12-02 08:08:49 UTC  CROP  P01 P01_c01.jpg scan_box=1095,15,1281,115 size=700x376
2026-12-02 08:08:49 UTC  CROP  P02 P02_c01.jpg scan_box=1273,173,1407,246 size=700x381
2026-12-02 08:08:50 UTC  CROP  P03 P03_c01.jpg scan_box=1047,370,1189,470 size=700x493
2026-12-02 08:08:50 UTC  CROP  P03 P03_c02.jpg scan_box=1299,372,1537,474 size=700x300
2026-12-02 08:08:50 UTC  CROP  P04 P04_c01.jpg scan_box=406,513,510,635 size=597x700
2026-12-02 08:08:50 UTC  CROP  P05 P05_c01.jpg scan_box=750,513,1367,609 size=700x109
2026-12-02 08:08:50 UTC  CROP  P06 P06_c01.jpg scan_box=583,584,1143,698 size=700x142
2026-12-02 08:08:50 UTC  CROP  P07 P07_c01.jpg scan_box=1342,684,1690,811 size=700x255
2026-12-02 08:08:51 UTC  CROP  P08 P08_c01.jpg scan_box=838,811,1423,900 size=700x106
2026-12-02 08:08:51 UTC  CROP  P09 P09_c01.jpg scan_box=1332,793,1615,880 size=700x215
2026-12-02 08:08:51 UTC  CROP  P10 P10_c01.jpg scan_box=322,914,961,1017 size=700x113
2026-12-02 08:08:51 UTC  CROP  P12 P12_c01.jpg scan_box=249,1020,615,1133 size=700x216
2026-12-02 08:08:51 UTC  CROP  P15 P15_c01.jpg scan_box=346,1168,705,1441 size=700x532
2026-12-02 08:08:51 UTC  CROP  P15 P15_c02.jpg scan_box=849,1253,971,1336 size=700x476
2026-12-02 08:08:52 UTC  CROP  P16 P16_c01.jpg scan_box=679,1519,1364,1632 size=700x115
2026-12-02 08:08:52 UTC  CROP  P16 P16_c02.jpg scan_box=1133,1872,1619,1984 size=700x161
2026-12-02 08:08:52 UTC  CROP  P17 P17_c01.jpg scan_box=1444,452,1693,573 size=700x340 on=page.jpg
2026-12-02 08:08:52 UTC  CROP  P18 P18_c01.jpg scan_box=8,1074,329,1439 size=616x700 on=page.jpg
2026-12-02 08:11:45 UTC  READINGS  places=16 letters=30 seen_sha256=ea171313eeee2151039d30531e2c05673672f4e948226e2d4a35e00ad0774ca5
2026-12-02 08:12:56 UTC  CROP  P16 P16_c03.jpg scan_box=303,1618,563,1716 size=700x264
2026-12-02 08:17:43 UTC  APPLY  places=16 changed=15 page_sha256=efe8fc403b415bacde4131e1d6bd2ad6d7def3e0e02d58c49f25cc41fb2485af answers_sha256=f5c394bdca2ffb43784a27c82e9d81f0ba574b01f74e3f3545e398379e165c2f unknown_commands=0
2026-12-02 08:17:43 UTC  DONE  all conditions hold
2026-12-02 08:18:54 UTC  DONE  all conditions hold
```
