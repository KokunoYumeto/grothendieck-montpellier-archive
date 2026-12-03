# How the run worked: Q156x7_16_156-7_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_16_156-7_087

Page: cote 156-7, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 15:36:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:04:28 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=18
2026-12-03 15:06:10 UTC  CROP  P01 P01_c01.jpg scan_box=361,158,630,223 size=700x169
2026-12-03 15:06:10 UTC  CROP  P02 P02_c01.jpg scan_box=357,219,1035,281 size=700x64
2026-12-03 15:06:10 UTC  CROP  P03 P03_c01.jpg scan_box=270,371,566,485 size=700x270
2026-12-03 15:06:11 UTC  CROP  P04 P04_c01.jpg scan_box=494,606,732,743 size=700x403
2026-12-03 15:06:11 UTC  CROP  P04 P04_c02.jpg scan_box=948,500,1194,594 size=700x267
2026-12-03 15:06:11 UTC  CROP  P05 P05_c01.jpg scan_box=909,743,1105,822 size=700x282
2026-12-03 15:06:11 UTC  CROP  P06 P06_c01.jpg scan_box=281,1166,702,1316 size=700x249
2026-12-03 15:06:11 UTC  CROP  P07 P07_c01.jpg scan_box=282,1400,714,1525 size=700x203
2026-12-03 15:06:11 UTC  CROP  P08 P08_c01.jpg scan_box=1238,1462,1641,1691 size=700x398
2026-12-03 15:06:12 UTC  CROP  P09 P09_c01.jpg scan_box=766,1706,983,1794 size=700x284
2026-12-03 15:06:12 UTC  CROP  P10 P10_c01.jpg scan_box=1014,1688,1586,1815 size=700x155
2026-12-03 15:06:12 UTC  CROP  P11 P11_c01.jpg scan_box=435,1884,628,1997 size=700x410
2026-12-03 15:07:05 UTC  CROP  P12 P12_c01.jpg scan_box=446,1997,844,2085 size=700x155
2026-12-03 15:07:05 UTC  CROP  P13 P13_c01.jpg scan_box=1306,1945,1485,2034 size=700x348
2026-12-03 15:07:06 UTC  CROP  P14 P14_c01.jpg scan_box=801,2082,920,2156 size=700x435
2026-12-03 15:07:06 UTC  CROP  P16 P16_c01.jpg scan_box=295,2166,565,2232 size=700x171
2026-12-03 15:07:06 UTC  CROP  P17 P17_c01.jpg scan_box=381,2228,488,2305 size=700x504
2026-12-03 15:07:06 UTC  CROP  P19 P19_c01.jpg scan_box=4,38,590,449 size=700x491
2026-12-03 15:07:06 UTC  CROP  P19 P19_c02.jpg scan_box=505,1,903,252 size=700x441 on=G01
2026-12-03 15:07:07 UTC  CROP  X01 X01_c01.jpg scan_box=1199,2036,1304,2134 size=700x653 on=G05
2026-12-03 15:08:18 UTC  CROP  P19 P19_c03.jpg scan_box=9,557,491,1189 size=534x700
2026-12-03 15:08:19 UTC  CROP  P19 P19_c04.jpg scan_box=238,199,824,721 size=700x624 on=page.jpg
2026-12-03 15:09:35 UTC  READINGS  places=17 letters=33 seen_sha256=80be470cc11044cc251a6e197fd5c04e63ce024cbdd1ede6a85506de8004e190
2026-12-03 15:11:06 UTC  CROP  P11 P11_c02.jpg scan_box=257,1909,335,1988 size=691x700
2026-12-03 15:11:06 UTC  CROP  X01 X01_c02.jpg scan_box=904,272,1125,359 size=700x276 on=G01
2026-12-03 15:14:55 UTC  APPLY  places=17 changed=14 page_sha256=01ec2088eeff08bf922240dd9dfd4d6cd41bfda43fd5e9d449a67465f02fb601 answers_sha256=cb3525ed8d4232a753f006f8ca65456e82734e1f6d9bc20bb1a8867f01ce6ed3 unknown_commands=0
2026-12-03 15:14:56 UTC  DONE  all conditions hold
2026-12-03 15:36:51 UTC  DONE  all conditions hold
```
