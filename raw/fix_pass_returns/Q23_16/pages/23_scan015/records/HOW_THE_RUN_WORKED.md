# How the run worked: Q23_16_23_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_16_23_015

Page: cote 23, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:50 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=19
2026-12-02 11:41:26 UTC  CROP  P02 P02_c01.jpg scan_box=681,184,838,358 size=632x700
2026-12-02 11:41:26 UTC  CROP  P03 P03_c01.jpg scan_box=1129,295,1460,434 size=700x294
2026-12-02 11:41:27 UTC  CROP  P04 P04_c01.jpg scan_box=1377,361,1480,445 size=700x571
2026-12-02 11:41:27 UTC  CROP  P05 P05_c01.jpg scan_box=371,706,511,773 size=700x335
2026-12-02 11:41:27 UTC  CROP  P06 P06_c01.jpg scan_box=1586,677,1707,765 size=700x509
2026-12-02 11:41:27 UTC  CROP  P07 P07_c01.jpg scan_box=1165,796,1253,858 size=700x493
2026-12-02 11:41:28 UTC  CROP  P08 P08_c01.jpg scan_box=568,1139,653,1239 size=595x700
2026-12-02 11:41:28 UTC  CROP  P12 P12_c01.jpg scan_box=667,1414,769,1503 size=700x611
2026-12-02 11:41:28 UTC  CROP  P14 P14_c01.jpg scan_box=324,1531,429,1616 size=700x567
2026-12-02 11:41:28 UTC  CROP  P15 P15_c01.jpg scan_box=781,1541,1032,1632 size=700x254
2026-12-02 11:41:28 UTC  CROP  P16 P16_c01.jpg scan_box=353,1639,684,1713 size=700x156
2026-12-02 11:41:28 UTC  CROP  P17 P17_c01.jpg scan_box=762,1622,984,1709 size=700x274
2026-12-02 11:41:29 UTC  CROP  P18 P18_c01.jpg scan_box=1361,1738,1527,1823 size=700x358
2026-12-02 11:41:29 UTC  CROP  P19 P19_c01.jpg scan_box=720,1924,809,1986 size=700x488
2026-12-02 11:42:59 UTC  READINGS  places=18 letters=35 seen_sha256=18253f5207daa54bebffdbfc79d2abb97cb5ca14397a2a7b9321768c08a38bff
2026-12-02 11:44:26 UTC  CROP  X01 X01_c01.jpg scan_box=680,1429,753,1495 size=700x633 on=G03
2026-12-02 11:45:44 UTC  APPLY  places=18 changed=4 page_sha256=4842bd83d5de7428bc9d0768e905b94f93380c0123a98b55439d57dc17e497e8 answers_sha256=7c905a9c9d187a6d0780fdbcf2daed788612ba6b3c05e2925c4da04804ae7f67 unknown_commands=0
2026-12-02 11:45:45 UTC  DONE  all conditions hold
2026-12-02 12:02:19 UTC  DONE  all conditions hold
```
