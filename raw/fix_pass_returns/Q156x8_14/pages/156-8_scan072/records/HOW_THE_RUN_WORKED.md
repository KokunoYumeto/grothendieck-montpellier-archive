# How the run worked: Q156x8_14_156-8_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_14_156-8_072

Page: cote 156-8, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 12:06:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:01:02 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=23
2026-12-03 12:01:54 UTC  CROP  P02 P02_c01.jpg scan_box=1069,210,1224,292 size=700x370
2026-12-03 12:01:54 UTC  CROP  P03 P03_c01.jpg scan_box=1370,212,1624,284 size=700x198
2026-12-03 12:01:55 UTC  CROP  P04 P04_c01.jpg scan_box=612,666,710,771 size=653x700
2026-12-03 12:01:55 UTC  CROP  P05 P05_c01.jpg scan_box=313,989,497,1074 size=700x323
2026-12-03 12:01:55 UTC  CROP  P06 P06_c01.jpg scan_box=461,901,751,1064 size=700x393
2026-12-03 12:01:55 UTC  CROP  P07 P07_c01.jpg scan_box=698,957,820,1038 size=700x465
2026-12-03 12:01:55 UTC  CROP  P09 P09_c01.jpg scan_box=1337,1036,1519,1096 size=700x231
2026-12-03 12:01:55 UTC  CROP  P10 P10_c01.jpg scan_box=1250,1109,1623,1210 size=700x190
2026-12-03 12:01:56 UTC  CROP  P11 P11_c01.jpg scan_box=1380,1271,1486,1350 size=700x522
2026-12-03 12:01:56 UTC  CROP  P16 P16_c01.jpg scan_box=1310,1846,1422,1954 size=700x675
2026-12-03 12:01:56 UTC  CROP  P17 P17_c01.jpg scan_box=697,1943,935,2048 size=700x309
2026-12-03 12:01:56 UTC  CROP  P18 P18_c01.jpg scan_box=1076,1940,1356,2042 size=700x255
2026-12-03 12:01:56 UTC  CROP  P19 P19_c01.jpg scan_box=1490,1940,1590,2026 size=700x602
2026-12-03 12:01:56 UTC  CROP  P20 P20_c01.jpg scan_box=326,2069,550,2143 size=700x231
2026-12-03 12:01:57 UTC  CROP  P21 P21_c01.jpg scan_box=597,2111,1031,2191 size=700x129 on=G05
2026-12-03 12:01:57 UTC  CROP  P22 P22_c01.jpg scan_box=1112,2096,1518,2218 size=700x210 on=G05
2026-12-03 12:01:57 UTC  CROP  P23 P23_c01.jpg scan_box=1206,2169,1593,2244 size=700x136
2026-12-03 12:01:57 UTC  CROP  P24 P24_c01.jpg scan_box=11,2048,410,2335 size=700x504 on=page.jpg
2026-12-03 12:03:39 UTC  READINGS  places=22 letters=43 seen_sha256=5981f53b4040aecf202fd4cdd199d0492ae951a1d1d1e349363801f3cacb0d57
2026-12-03 12:04:56 UTC  CROP  P16 P16_c02.jpg scan_box=1163,1473,1289,1538 size=700x361 on=G04
2026-12-03 12:04:56 UTC  CROP  P18 P18_c02.jpg scan_box=1076,1943,1207,2041 size=700x524
2026-12-03 12:04:56 UTC  CROP  P24 P24_c02.jpg scan_box=36,2164,216,2253 size=700x346 on=G05
2026-12-03 12:04:56 UTC  CROP  P20 P20_c02.jpg scan_box=399,2082,547,2145 size=700x298 on=G05
2026-12-03 12:06:53 UTC  APPLY  places=22 changed=11 page_sha256=1ebbab639d0c328abcc5ad7b019210d2ba24d9eff131db5421e88f7e9f7b93e5 answers_sha256=5db15e40daf45072b21d4dd133036063758a1b450ea1b3a58dc1261963923c46 unknown_commands=0
2026-12-03 12:06:53 UTC  DONE  all conditions hold
```
