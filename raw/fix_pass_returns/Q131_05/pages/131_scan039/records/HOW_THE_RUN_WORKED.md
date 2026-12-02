# How the run worked: Q131_05_131_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_05_131_039

Page: cote 131, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:26 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=19
2026-12-02 09:26:05 UTC  CROP  P01 P01_c01.jpg scan_box=913,87,1043,178 size=700x490
2026-12-02 09:26:05 UTC  CROP  P02 P02_c01.jpg scan_box=1291,209,1510,306 size=700x310
2026-12-02 09:26:05 UTC  CROP  P03 P03_c01.jpg scan_box=655,1071,906,1156 size=700x237
2026-12-02 09:26:05 UTC  CROP  P04 P04_c01.jpg scan_box=1442,1074,1640,1151 size=700x272
2026-12-02 09:26:05 UTC  CROP  P10 P10_c01.jpg scan_box=1106,1416,1318,1563 size=700x485
2026-12-02 09:26:05 UTC  CROP  P13 P13_c01.jpg scan_box=559,1732,812,1828 size=700x266 on=G04
2026-12-02 09:26:06 UTC  CROP  P14 P14_c01.jpg scan_box=588,1803,786,1883 size=700x283
2026-12-02 09:26:06 UTC  CROP  P15 P15_c01.jpg scan_box=1002,1868,1330,1948 size=700x171
2026-12-02 09:26:06 UTC  CROP  P16 P16_c01.jpg scan_box=383,1947,599,2024 size=700x250
2026-12-02 09:26:06 UTC  CROP  P18 P18_c01.jpg scan_box=1213,2030,1340,2093 size=700x347
2026-12-02 09:26:06 UTC  CROP  P19 P19_c01.jpg scan_box=1362,2018,1585,2104 size=700x270
2026-12-02 09:26:06 UTC  CROP  P20 P20_c01.jpg scan_box=37,1031,380,1523 size=488x700 on=G03
2026-12-02 09:28:18 UTC  READINGS  places=12 letters=22 seen_sha256=f90713e5a4b26346542f965007a14ba4c5fa5fdef06823de4bb7134034a963b4
2026-12-02 09:30:04 UTC  CROP  X01 X01_c01.jpg scan_box=836,949,1093,1073 size=700x338 on=G02
2026-12-02 09:30:04 UTC  CROP  X02 X02_c01.jpg scan_box=384,1170,473,1247 size=700x606 on=G03
2026-12-02 09:30:04 UTC  CROP  X03 X03_c01.jpg scan_box=1379,1145,1597,1234 size=700x286 on=G03
2026-12-02 09:31:48 UTC  APPLY  places=12 changed=10 page_sha256=d4dc704220bb95844f505534c3a2225c707618aa4c3375faccdd9a2710433ff8 answers_sha256=4f5e46010cde15167ae36358a565c300a6bdcb6df2c16804aee10f31add50ac2 unknown_commands=0
2026-12-02 09:31:48 UTC  DONE  all conditions hold
2026-12-02 09:42:19 UTC  APPLY  places=12 changed=10 page_sha256=d4dc704220bb95844f505534c3a2225c707618aa4c3375faccdd9a2710433ff8 answers_sha256=51bb9e15b6627769e34055ea56698ab8ace6d9370abe52e6592eb942900908e8 unknown_commands=0
2026-12-02 09:42:19 UTC  DONE  all conditions hold
2026-12-02 09:43:19 UTC  DONE  all conditions hold
```
