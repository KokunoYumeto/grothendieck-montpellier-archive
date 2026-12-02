# How the run worked: Q19_12_19_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_12_19_069

Page: cote 19, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:18:35 UTC  PLACES  places=15 pictures=2 his=0 placed_by_map=19
2026-12-02 13:20:00 UTC  CROP  P01 P01_c01.jpg scan_box=330,85,450,162 size=700x449
2026-12-02 13:20:01 UTC  CROP  P03 P03_c01.jpg scan_box=1012,90,1120,174 size=700x544
2026-12-02 13:20:01 UTC  CROP  P04 P04_c01.jpg scan_box=1076,24,1461,151 size=700x231
2026-12-02 13:20:01 UTC  CROP  P04 P04_c02.jpg scan_box=1441,27,1581,109 size=700x410
2026-12-02 13:20:01 UTC  CROP  P05 P05_c01.jpg scan_box=631,178,1016,274 size=700x175
2026-12-02 13:20:01 UTC  CROP  P05 P05_c02.jpg scan_box=859,182,1006,257 size=700x357
2026-12-02 13:20:01 UTC  CROP  P06 P06_c01.jpg scan_box=308,267,515,363 size=700x325
2026-12-02 13:20:02 UTC  CROP  P07 P07_c01.jpg scan_box=606,266,788,352 size=700x331
2026-12-02 13:20:02 UTC  CROP  P08 P08_c01.jpg scan_box=1216,265,1339,308 size=700x245
2026-12-02 13:20:02 UTC  CROP  P09 P09_c01.jpg scan_box=1062,379,1308,460 size=700x230
2026-12-02 13:20:02 UTC  CROP  P11 P11_c01.jpg scan_box=324,509,590,559 size=700x132
2026-12-02 13:20:02 UTC  CROP  P13 P13_c01.jpg scan_box=694,573,810,646 size=700x441
2026-12-02 13:20:02 UTC  CROP  P14 P14_c01.jpg scan_box=1498,507,1675,581 size=700x293
2026-12-02 13:20:03 UTC  CROP  P15 P15_c01.jpg scan_box=319,666,760,740 size=700x117
2026-12-02 13:20:03 UTC  CROP  P16 P16_c01.jpg scan_box=791,648,1027,710 size=700x184
2026-12-02 13:20:03 UTC  CROP  P18 P18_c01.jpg scan_box=665,726,775,788 size=700x395
2026-12-02 13:20:03 UTC  CROP  P20 P20_c01.jpg scan_box=3,2022,292,2161 size=700x337 on=page.jpg
2026-12-02 13:20:03 UTC  CROP  X01 X01_c01.jpg scan_box=1437,114,1576,162 size=700x242 on=G01
2026-12-02 13:21:36 UTC  READINGS  places=15 letters=29 seen_sha256=d7917a52b892bd3844a186236c3502f53a55654cff950ec0ff18f6b54a85fd54
2026-12-02 13:25:03 UTC  APPLY  places=15 changed=6 page_sha256=aa481e71902102790f3adcf41cc741ac4c9f2d42d8d0cf725406f12455762535 answers_sha256=61fbae768365beb5d0861e05f2a04fe52bbef82be89dd6d009332546e4e97b6a unknown_commands=0
2026-12-02 13:25:03 UTC  DONE  all conditions hold
2026-12-02 13:27:20 UTC  DONE  all conditions hold
```
