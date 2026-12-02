# How the run worked: Q93_22_93_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_22_93_053

Page: cote 93, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 13:42:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:23:23 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=13
2026-12-02 13:25:17 UTC  CROP  P01 P01_c01.jpg scan_box=396,35,778,153 size=700x216 on=page.jpg
2026-12-02 13:25:17 UTC  CROP  P01 P01_c02.jpg scan_box=460,148,827,316 size=700x320
2026-12-02 13:25:17 UTC  CROP  P04 P04_c01.jpg scan_box=1302,819,1462,877 size=700x254
2026-12-02 13:25:17 UTC  CROP  P05 P05_c01.jpg scan_box=593,891,692,947 size=700x396
2026-12-02 13:25:17 UTC  CROP  P08 P08_c01.jpg scan_box=1408,1394,1528,1459 size=700x379
2026-12-02 13:25:18 UTC  CROP  P11 P11_c01.jpg scan_box=1333,1624,1711,1681 size=700x106
2026-12-02 13:25:18 UTC  CROP  P13 P13_c01.jpg scan_box=644,2029,801,2120 size=700x406
2026-12-02 13:25:18 UTC  CROP  P14 P14_c01.jpg scan_box=106,153,440,298 size=700x304 on=page.jpg
2026-12-02 13:25:18 UTC  CROP  P15 P15_c01.jpg scan_box=412,145,845,326 size=700x293 on=page.jpg
2026-12-02 13:25:18 UTC  CROP  X01 X01_c01.jpg scan_box=652,659,1014,758 size=700x191 on=page.jpg
2026-12-02 13:27:05 UTC  CROP  P01 P01_c03.jpg scan_box=471,151,554,242 size=638x700
2026-12-02 13:27:42 UTC  READINGS  places=9 letters=18 seen_sha256=8df7f6e8aad6f10718e1feb97056d9dc3011a87a490272491d3eea7aeebcb1b5
2026-12-02 13:28:31 UTC  CROP  P15 P15_c02.jpg scan_box=225,369,799,466 size=700x118 on=G01
2026-12-02 13:31:28 UTC  APPLY  places=9 changed=7 page_sha256=c48b969cb8dd83eface9aa8f36e1b5eb6a9cfe692ad0cff46c0545d86dd70836 answers_sha256=ffc51657035b8e9bbb62de0b71caf973614719ec75ee47aaae3b2ed25037acd9 unknown_commands=0
2026-12-02 13:31:28 UTC  DONE  all conditions hold
2026-12-02 13:42:24 UTC  DONE  all conditions hold
```
