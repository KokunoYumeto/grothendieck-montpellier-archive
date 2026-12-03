# How the run worked: Q156x8_23_156-8_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_23_156-8_116

Page: cote 156-8, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 14:17:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:11:52 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=13
2026-12-03 14:13:22 UTC  CROP  P01 P01_c01.jpg scan_box=807,270,965,348 size=700x346
2026-12-03 14:13:22 UTC  CROP  P02 P02_c01.jpg scan_box=770,529,1414,655 size=700x137 on=G02
2026-12-03 14:13:22 UTC  CROP  P03 P03_c01.jpg scan_box=1153,781,1658,910 size=700x179
2026-12-03 14:13:22 UTC  CROP  P03 P03_c02.jpg scan_box=376,935,947,1055 size=700x147
2026-12-03 14:13:23 UTC  CROP  P03 P03_c03.jpg scan_box=935,1000,1335,1099 size=700x173
2026-12-03 14:13:23 UTC  CROP  P03 P03_c04.jpg scan_box=1360,1181,1663,1318 size=700x317
2026-12-03 14:13:23 UTC  CROP  P04 P04_c01.jpg scan_box=495,1368,1119,1543 size=700x196
2026-12-03 14:13:23 UTC  CROP  P05 P05_c01.jpg scan_box=684,1451,803,1544 size=700x547
2026-12-03 14:13:23 UTC  CROP  P08 P08_c01.jpg scan_box=425,1656,650,1788 size=700x411
2026-12-03 14:13:23 UTC  CROP  P09 P09_c01.jpg scan_box=983,1624,1289,1736 size=700x256
2026-12-03 14:13:23 UTC  CROP  P10 P10_c01.jpg scan_box=1182,1701,1603,1801 size=700x166
2026-12-03 14:13:24 UTC  CROP  P11 P11_c01.jpg scan_box=635,1881,967,2011 size=700x274
2026-12-03 14:13:24 UTC  CROP  P11 P11_c02.jpg scan_box=1163,1857,1560,1969 size=700x197
2026-12-03 14:13:24 UTC  CROP  P13 P13_c01.jpg scan_box=1381,1956,1531,2033 size=700x359
2026-12-03 14:14:56 UTC  READINGS  places=10 letters=16 seen_sha256=6f924fd5d8899597aea6c26b08ccf569d8f92d1aac93ae4f0e5a8adea616f115
2026-12-03 14:17:46 UTC  APPLY  places=10 changed=9 page_sha256=f7ff032712a00095f93bde9f79b276ad677f8eaa205b77f6301f7a19d247e331 answers_sha256=67154ae9481d31122f93291f1b3c8fa153dc22f08cfca91785cf66c9c98a4438 unknown_commands=0
2026-12-03 14:17:47 UTC  DONE  all conditions hold
```
