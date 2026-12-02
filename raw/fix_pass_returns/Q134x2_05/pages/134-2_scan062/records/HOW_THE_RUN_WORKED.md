# How the run worked: Q134x2_05_134-2_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_05_134-2_062

Page: cote 134-2, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:27:38 UTC  PLACES  places=16 pictures=7 his=3 placed_by_map=31
2026-12-02 12:29:02 UTC  CROP  P01 P01_c01.jpg scan_box=304,225,353,284 size=581x700
2026-12-02 12:29:02 UTC  CROP  P02 P02_c01.jpg scan_box=738,218,811,282 size=700x614
2026-12-02 12:29:02 UTC  CROP  P04 P04_c01.jpg scan_box=1554,226,1625,281 size=700x542
2026-12-02 12:29:02 UTC  CROP  P07 P07_c01.jpg scan_box=778,426,890,479 size=700x331
2026-12-02 12:29:02 UTC  CROP  P08 P08_c01.jpg scan_box=386,493,437,556 size=567x700
2026-12-02 12:29:03 UTC  CROP  P09 P09_c01.jpg scan_box=438,488,517,552 size=700x567
2026-12-02 12:29:03 UTC  CROP  P11 P11_c01.jpg scan_box=1541,549,1664,604 size=700x313
2026-12-02 12:29:03 UTC  CROP  P14 P14_c01.jpg scan_box=387,880,583,953 size=700x261
2026-12-02 12:29:03 UTC  CROP  P14 P14_c02.jpg scan_box=587,880,871,961 size=700x200
2026-12-02 12:29:03 UTC  CROP  P15 P15_c01.jpg scan_box=1286,875,1362,942 size=700x617
2026-12-02 12:29:04 UTC  CROP  P18 P18_c01.jpg scan_box=709,1215,773,1274 size=700x645
2026-12-02 12:29:04 UTC  CROP  P19 P19_c01.jpg scan_box=735,1228,822,1288 size=700x483
2026-12-02 12:29:04 UTC  CROP  P23 P23_c01.jpg scan_box=1035,1386,1535,1469 size=700x116
2026-12-02 12:29:04 UTC  CROP  P35 P35_c01.jpg scan_box=20,2147,465,2325 size=700x280 on=page.jpg
2026-12-02 12:30:47 UTC  READINGS  places=16 letters=31 seen_sha256=7534c8e03dd92274448a7fcd8c6775ff2d35a8a83693ba3cf0f71fbd43189dda
2026-12-02 12:32:15 UTC  CROP  P35 P35_c02.jpg scan_box=378,1721,506,1773 size=700x284 on=G06
2026-12-02 12:32:16 UTC  CROP  X01 X01_c01.jpg scan_box=706,1218,822,1288 size=700x422 on=G04
2026-12-02 12:32:16 UTC  CROP  P10 P10_c01.jpg scan_box=302,551,687,608 size=700x104 on=G02
2026-12-02 12:33:08 UTC  CROP  X02 X02_c01.jpg scan_box=775,125,921,222 size=700x465 on=page.jpg
2026-12-02 12:35:23 UTC  APPLY  places=16 changed=5 page_sha256=874f4e37d3aa25a0bad0dbc9de94bbb52735efb65eb64e6251d4d4f7cf043d8b answers_sha256=8bdef5d9813603fd910740a0067eb77a8525a55f63f7581750c7a674acc21ffa unknown_commands=0
2026-12-02 12:35:23 UTC  DONE  all conditions hold
2026-12-02 12:54:06 UTC  DONE  all conditions hold
```
