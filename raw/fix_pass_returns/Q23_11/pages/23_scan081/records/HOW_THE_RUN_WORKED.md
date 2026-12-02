# How the run worked: Q23_11_23_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_11_23_081

Page: cote 23, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:58 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=9
2026-12-02 09:04:16 UTC  CROP  P01 P01_c01.jpg scan_box=194,150,360,211 size=700x257
2026-12-02 09:04:16 UTC  CROP  P02 P02_c01.jpg scan_box=490,110,606,252 size=572x700
2026-12-02 09:04:16 UTC  CROP  P02 P02_c02.jpg scan_box=715,186,927,280 size=700x310
2026-12-02 09:04:17 UTC  CROP  P02 P02_c03.jpg scan_box=1053,42,1253,201 size=700x556
2026-12-02 09:04:17 UTC  CROP  P03 P03_c01.jpg scan_box=732,401,1250,649 size=700x335 on=G02
2026-12-02 09:04:18 UTC  CROP  P03 P03_c02.jpg scan_box=104,333,287,540 size=619x700 on=G02
2026-12-02 09:04:18 UTC  CROP  P04 P04_c01.jpg scan_box=133,494,434,734 size=700x558 on=G02
2026-12-02 09:04:19 UTC  CROP  P05 P05_c01.jpg scan_box=100,775,394,878 size=700x245
2026-12-02 09:04:19 UTC  CROP  P05 P05_c02.jpg scan_box=472,742,813,846 size=700x213
2026-12-02 09:04:20 UTC  CROP  P06 P06_c01.jpg scan_box=1309,503,1623,790 size=700x640 on=page.jpg
2026-12-02 09:05:38 UTC  CROP  P07 P07_c01.jpg scan_box=731,1939,891,2010 size=700x311 on=G05
2026-12-02 09:05:38 UTC  CROP  P07 P07_c02.jpg scan_box=285,1732,414,1795 size=700x342 on=G05
2026-12-02 09:05:39 UTC  CROP  P08 P08_c01.jpg scan_box=913,1446,1144,1583 size=700x415 on=G04
2026-12-02 09:05:39 UTC  CROP  P08 P08_c02.jpg scan_box=256,1516,774,1594 size=700x105 on=G04
2026-12-02 09:05:40 UTC  CROP  P09 P09_c01.jpg scan_box=395,1250,647,1293 size=700x119 on=G04
2026-12-02 09:05:40 UTC  CROP  P09 P09_c02.jpg scan_box=416,1302,882,1368 size=700x99 on=G04
2026-12-02 09:06:33 UTC  READINGS  places=9 letters=18 seen_sha256=eea455672c100ed5e49c976ef4f3ae66496543bc95b4c456197ea36bd1984e01
2026-12-02 09:08:36 UTC  CROP  P07 P07_c03.jpg scan_box=790,1732,1021,1793 size=700x185 on=G05
2026-12-02 09:10:57 UTC  APPLY  places=9 changed=3 page_sha256=84da3047069e5ada823fc9758abe2c653647158de11f31187c0f44ae692f4fbd answers_sha256=561a395182e2fa43b38af795dbbd763ddc93eaf1e6923c4172db4ab350f5ae47 unknown_commands=0
2026-12-02 09:10:57 UTC  DONE  all conditions hold
2026-12-02 09:32:24 UTC  DONE  all conditions hold
2026-12-02 09:33:58 UTC  DONE  all conditions hold
```
