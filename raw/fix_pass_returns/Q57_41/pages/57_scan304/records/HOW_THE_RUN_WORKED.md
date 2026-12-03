# How the run worked: Q57_41_57_304

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_41_57_304

Page: cote 57, scan 304. Written by tools/done.py from out/progress.log, 2026-12-03 11:55:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:51:27 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-03 11:52:28 UTC  CROP  P01 P01_c01.jpg scan_box=45,83,522,468 size=700x565 on=page.jpg
2026-12-03 11:52:28 UTC  CROP  P02 P02_c01.jpg scan_box=618,109,865,186 size=700x218
2026-12-03 11:52:29 UTC  CROP  P02 P02_c02.jpg scan_box=910,111,1027,189 size=700x467
2026-12-03 11:52:29 UTC  CROP  P03 P03_c01.jpg scan_box=536,206,713,288 size=700x324
2026-12-03 11:52:29 UTC  CROP  P04 P04_c01.jpg scan_box=656,278,1005,354 size=700x152
2026-12-03 11:52:29 UTC  CROP  P04 P04_c02.jpg scan_box=699,345,1290,490 size=700x172
2026-12-03 11:52:29 UTC  CROP  P06 P06_c01.jpg scan_box=391,1090,604,1174 size=700x276
2026-12-03 11:52:29 UTC  CROP  P07 P07_c01.jpg scan_box=367,1175,448,1237 size=700x536
2026-12-03 11:52:30 UTC  CROP  P08 P08_c01.jpg scan_box=473,1233,818,1327 size=700x191
2026-12-03 11:52:30 UTC  CROP  P08 P08_c02.jpg scan_box=914,1221,1338,1309 size=700x145
2026-12-03 11:52:30 UTC  CROP  P09 P09_c01.jpg scan_box=529,1652,829,1760 size=700x252
2026-12-03 11:52:30 UTC  CROP  P09 P09_c02.jpg scan_box=940,1631,1225,1743 size=700x275
2026-12-03 11:52:30 UTC  CROP  P09 P09_c03.jpg scan_box=1306,1620,1658,1734 size=700x227
2026-12-03 11:52:30 UTC  CROP  P10 P10_c01.jpg scan_box=569,1912,902,2027 size=700x242
2026-12-03 11:52:31 UTC  CROP  P10 P10_c02.jpg scan_box=998,1899,1496,2019 size=700x169
2026-12-03 11:52:31 UTC  CROP  P11 P11_c01.jpg scan_box=1100,2020,1416,2115 size=700x210
2026-12-03 11:52:31 UTC  CROP  P11 P11_c02.jpg scan_box=1364,1968,1677,2140 size=700x385 on=page.jpg
2026-12-03 11:52:31 UTC  CROP  P12 P12_c01.jpg scan_box=709,2076,1048,2147 size=700x147
2026-12-03 11:52:31 UTC  CROP  P13 P13_c01.jpg scan_box=1215,30,1658,267 size=700x374 on=page.jpg
2026-12-03 11:53:44 UTC  READINGS  places=12 letters=24 seen_sha256=036f0c17e59f1c3ced08ded993bf84a2da59734e48e350dcc967f871ae9a8c6e
2026-12-03 11:54:45 UTC  CROP  X01 X01_c01.jpg scan_box=300,2037,499,2107 size=700x246 on=G04
2026-12-03 11:55:57 UTC  APPLY  places=12 changed=7 page_sha256=ebef0697c36b79de2ae972580454090729f9836416717c34783e822b80d072d8 answers_sha256=f482ac41ec20887e7e81f37268cf9b38a8c7b8c92f87b2159c02e597a52a01f3 unknown_commands=0
2026-12-03 11:55:57 UTC  DONE  all conditions hold
```
