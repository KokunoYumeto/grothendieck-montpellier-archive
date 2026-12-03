# How the run worked: Q57_42_57_314

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_42_57_314

Page: cote 57, scan 314. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:18:32 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=27
2026-12-03 18:19:26 UTC  CROP  P05 P05_c01.jpg scan_box=963,293,1135,394 size=700x411
2026-12-03 18:19:26 UTC  CROP  P06 P06_c01.jpg scan_box=471,484,654,549 size=700x249
2026-12-03 18:19:26 UTC  CROP  P07 P07_c01.jpg scan_box=251,560,502,654 size=700x262
2026-12-03 18:19:27 UTC  CROP  P09 P09_c01.jpg scan_box=474,609,681,714 size=700x355
2026-12-03 18:19:27 UTC  CROP  P12 P12_c01.jpg scan_box=415,736,584,811 size=700x311
2026-12-03 18:19:27 UTC  CROP  P13 P13_c01.jpg scan_box=1177,749,1342,842 size=700x395
2026-12-03 18:19:27 UTC  CROP  P15 P15_c01.jpg scan_box=427,1191,727,1271 size=700x187
2026-12-03 18:19:27 UTC  CROP  P16 P16_c01.jpg scan_box=1501,1099,1614,1191 size=700x570
2026-12-03 18:19:27 UTC  CROP  P17 P17_c01.jpg scan_box=714,1248,908,1339 size=700x328
2026-12-03 18:19:27 UTC  CROP  P19 P19_c01.jpg scan_box=305,1433,645,1526 size=700x191
2026-12-03 18:19:28 UTC  CROP  P20 P20_c01.jpg scan_box=319,1545,412,1619 size=700x557
2026-12-03 18:19:28 UTC  CROP  P22 P22_c01.jpg scan_box=1331,1610,1522,1691 size=700x297
2026-12-03 18:19:28 UTC  CROP  P23 P23_c01.jpg scan_box=1075,1798,1163,1866 size=700x541
2026-12-03 18:19:28 UTC  CROP  P25 P25_c01.jpg scan_box=1563,1928,1674,2021 size=700x586
2026-12-03 18:19:28 UTC  CROP  P28 P28_c01.jpg scan_box=18,357,232,498 size=700x461 on=G01
2026-12-03 18:19:28 UTC  CROP  P30 P30_c01.jpg scan_box=21,454,208,654 size=654x700 on=G01
2026-12-03 18:20:15 UTC  CROP  P17 P17_c02.jpg scan_box=878,1796,1054,1879 size=700x330 on=G04
2026-12-03 18:20:15 UTC  CROP  P30 P30_c02.jpg scan_box=217,1977,344,2121 size=617x700 on=G04
2026-12-03 18:20:48 UTC  READINGS  places=17 letters=34 seen_sha256=ef165747b225bbc0b0e1fda1b68c5b0672e726a58a572486767b5f39bd1b4a37
2026-12-03 18:22:17 UTC  CROP  X01 X01_c01.jpg scan_box=1105,1301,1612,1457 size=700x215 on=G03
2026-12-03 18:24:58 UTC  APPLY  places=17 changed=5 page_sha256=166ca5bb0107969023689c4f5eb851adef3d908fa1bc492094e00e835168abb5 answers_sha256=47e13b4645b7b39a1614754715c712d1243fb8d8fd3c4903182a933bd1d426fe unknown_commands=0
2026-12-03 18:24:58 UTC  DONE  all conditions hold
```
