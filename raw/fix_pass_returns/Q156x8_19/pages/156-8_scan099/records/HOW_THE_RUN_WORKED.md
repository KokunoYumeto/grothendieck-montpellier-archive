# How the run worked: Q156x8_19_156-8_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_19_156-8_099

Page: cote 156-8, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 14:36:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:48 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-03 14:29:53 UTC  CROP  P01 P01_c01.jpg scan_box=259,72,669,149 size=700x131
2026-12-03 14:29:54 UTC  CROP  P03 P03_c01.jpg scan_box=677,149,1132,246 size=700x149
2026-12-03 14:29:54 UTC  CROP  P04 P04_c01.jpg scan_box=1438,168,1539,220 size=700x360
2026-12-03 14:29:54 UTC  CROP  P06 P06_c01.jpg scan_box=441,440,510,511 size=680x700
2026-12-03 14:29:54 UTC  CROP  P08 P08_c01.jpg scan_box=546,736,741,882 size=700x524
2026-12-03 14:29:54 UTC  CROP  P08 P08_c02.jpg scan_box=741,792,953,916 size=700x409
2026-12-03 14:29:54 UTC  CROP  P12 P12_c01.jpg scan_box=469,1428,901,1538 size=700x178
2026-12-03 14:29:55 UTC  CROP  P12 P12_c02.jpg scan_box=1088,1517,1580,1653 size=700x193
2026-12-03 14:29:55 UTC  CROP  P12 P12_c03.jpg scan_box=450,1542,948,1659 size=700x164
2026-12-03 14:29:55 UTC  CROP  P13 P13_c01.jpg scan_box=1474,1728,1625,1812 size=700x389
2026-12-03 14:29:55 UTC  CROP  P14 P14_c01.jpg scan_box=283,1986,384,2068 size=700x568
2026-12-03 14:29:55 UTC  CROP  P15 P15_c01.jpg scan_box=294,2045,562,2155 size=700x287
2026-12-03 14:29:55 UTC  CROP  P16 P16_c01.jpg scan_box=953,2040,1100,2116 size=700x362
2026-12-03 14:29:55 UTC  CROP  P17 P17_c01.jpg scan_box=1235,2032,1365,2100 size=700x366
2026-12-03 14:29:56 UTC  CROP  P18 P18_c01.jpg scan_box=404,2142,471,2247 size=447x700
2026-12-03 14:29:56 UTC  CROP  P19 P19_c01.jpg scan_box=1451,2168,1564,2252 size=700x520
2026-12-03 14:31:14 UTC  READINGS  places=13 letters=24 seen_sha256=9d16367b9433239408637fdd1027a00e615be8f5b10be1b907c0696a8798d493
2026-12-03 14:32:36 UTC  CROP  P03 P03_c02.jpg scan_box=790,168,890,221 size=700x371
2026-12-03 14:32:36 UTC  CROP  P04 P04_c02.jpg scan_box=1429,408,1525,473 size=700x474
2026-12-03 14:35:27 UTC  APPLY  places=13 changed=6 page_sha256=3646aa0d5b2a544fd0ea78afff9da4d7bc870ff5003f3cd8092ec86b87fb883e answers_sha256=b434eee1eee20b5c0eecb3d45ed47cebfc22f5f9a95975322f48055cd7a673dc unknown_commands=0
2026-12-03 14:35:27 UTC  DONE  all conditions hold
2026-12-03 14:36:02 UTC  DONE  all conditions hold
```
