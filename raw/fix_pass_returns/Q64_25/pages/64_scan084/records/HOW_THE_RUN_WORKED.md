# How the run worked: Q64_25_64_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_25_64_084

Page: cote 64, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:34 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-03 15:44:41 UTC  CROP  P01 P01_c01.jpg scan_box=294,74,734,154 size=700x127
2026-12-03 15:44:41 UTC  CROP  P03 P03_c01.jpg scan_box=1134,236,1321,298 size=700x232
2026-12-03 15:44:41 UTC  CROP  P04 P04_c01.jpg scan_box=251,314,377,443 size=684x700
2026-12-03 15:44:41 UTC  CROP  P05 P05_c01.jpg scan_box=580,304,1069,431 size=700x182
2026-12-03 15:44:42 UTC  CROP  P06 P06_c01.jpg scan_box=950,367,1066,432 size=700x392
2026-12-03 15:44:42 UTC  CROP  P07 P07_c01.jpg scan_box=1159,553,1332,678 size=700x506
2026-12-03 15:44:42 UTC  CROP  P08 P08_c01.jpg scan_box=453,712,796,792 size=700x163
2026-12-03 15:44:43 UTC  CROP  P10 P10_c01.jpg scan_box=574,1069,821,1203 size=700x380
2026-12-03 15:44:43 UTC  CROP  P10 P10_c02.jpg scan_box=876,1076,1076,1192 size=700x406
2026-12-03 15:44:43 UTC  CROP  P11 P11_c01.jpg scan_box=1263,1380,1380,1474 size=700x562
2026-12-03 15:44:44 UTC  CROP  P12 P12_c01.jpg scan_box=861,1523,950,1583 size=700x472
2026-12-03 15:44:44 UTC  CROP  P17 P17_c01.jpg scan_box=1041,2140,1421,2254 size=700x210
2026-12-03 15:44:44 UTC  CROP  P18 P18_c01.jpg scan_box=254,2263,858,2346 size=700x96
2026-12-03 15:44:45 UTC  CROP  P19 P19_c01.jpg scan_box=1045,2235,1322,2346 size=700x281 on=G05
2026-12-03 15:45:42 UTC  READINGS  places=13 letters=22 seen_sha256=3edfa0763d47987c5f7ca6799149dfdad67b3ce153df2aa78fa8815815698f6c
2026-12-03 15:47:24 UTC  CROP  X01 X01_c01.jpg scan_box=811,460,1281,550 size=700x134 on=G01
2026-12-03 15:48:38 UTC  APPLY  places=13 changed=4 page_sha256=49adc4f2400fc7c008bdc415bbe53efa4b95a05958edf279f37edd087b3e31ce answers_sha256=136b52eae81bd5012b88b1306be6e74132de0288cb13c0d9fe07e6eaea2a39ec unknown_commands=0
2026-12-03 15:48:38 UTC  DONE  all conditions hold
2026-12-03 15:53:48 UTC  DONE  all conditions hold
```
