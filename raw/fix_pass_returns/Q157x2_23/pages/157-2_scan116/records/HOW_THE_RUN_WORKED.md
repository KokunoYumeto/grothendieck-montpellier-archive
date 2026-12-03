# How the run worked: Q157x2_23_157-2_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_23_157-2_116

Page: cote 157-2, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:40 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=21
2026-12-03 15:43:36 UTC  CROP  P01 P01_c01.jpg scan_box=690,104,883,183 size=700x287
2026-12-03 15:43:36 UTC  CROP  P02 P02_c01.jpg scan_box=244,296,347,391 size=700x646
2026-12-03 15:43:36 UTC  CROP  P06 P06_c01.jpg scan_box=401,486,471,549 size=700x630
2026-12-03 15:43:37 UTC  CROP  P07 P07_c01.jpg scan_box=490,522,916,622 size=700x164
2026-12-03 15:43:37 UTC  CROP  P07 P07_c02.jpg scan_box=1465,470,1664,581 size=700x390
2026-12-03 15:43:37 UTC  CROP  P08 P08_c01.jpg scan_box=438,608,608,700 size=700x379
2026-12-03 15:43:37 UTC  CROP  P09 P09_c01.jpg scan_box=688,570,1004,673 size=700x228
2026-12-03 15:43:38 UTC  CROP  P10 P10_c01.jpg scan_box=769,694,1056,818 size=700x302
2026-12-03 15:43:38 UTC  CROP  P10 P10_c02.jpg scan_box=1501,685,1666,784 size=700x420
2026-12-03 15:43:38 UTC  CROP  P11 P11_c01.jpg scan_box=1191,872,1510,971 size=700x217 on=G03
2026-12-03 15:43:38 UTC  CROP  P14 P14_c01.jpg scan_box=990,1012,1179,1083 size=700x263 on=G03
2026-12-03 15:43:38 UTC  CROP  P16 P16_c01.jpg scan_box=1107,1486,1356,1584 size=700x276
2026-12-03 15:43:39 UTC  CROP  P18 P18_c01.jpg scan_box=285,1666,852,1794 size=700x158
2026-12-03 15:45:18 UTC  READINGS  places=11 letters=11 seen_sha256=851287f40a40590e8c0b0f325ca12679bc1a9a634bbc9fbe1f59ba1e7490ae57
2026-12-03 15:46:28 UTC  CROP  P07 P07_c03.jpg scan_box=1058,504,1356,591 size=700x204
2026-12-03 15:47:20 UTC  APPLY  places=11 changed=6 page_sha256=c2e62c95e6b8c929708425c2b2ca6af5cb16ad1ac4275ebce60a276322585fe7 answers_sha256=a3034cd6012c36bb055e5757bd62671a09859f715aa4a4388426d023ee2831c7 unknown_commands=0
2026-12-03 15:47:20 UTC  DONE  all conditions hold
2026-12-03 15:52:00 UTC  DONE  all conditions hold
```
