# How the run worked: Q94_01_94_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_01_94_005

Page: cote 94, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:58 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-02 11:32:47 UTC  CROP  P02 P02_c01.jpg scan_box=236,515,475,597 size=700x240
2026-12-02 11:32:47 UTC  CROP  P03 P03_c01.jpg scan_box=810,671,912,786 size=621x700
2026-12-02 11:32:47 UTC  CROP  P04 P04_c01.jpg scan_box=259,765,383,865 size=700x565
2026-12-02 11:32:47 UTC  CROP  P05 P05_c01.jpg scan_box=1136,752,1365,836 size=700x257
2026-12-02 11:32:47 UTC  CROP  P06 P06_c01.jpg scan_box=263,888,474,959 size=700x236
2026-12-02 11:32:48 UTC  CROP  P08 P08_c01.jpg scan_box=709,865,964,946 size=700x222
2026-12-02 11:32:48 UTC  CROP  P10 P10_c01.jpg scan_box=525,1127,870,1201 size=700x150
2026-12-02 11:32:48 UTC  CROP  P12 P12_c01.jpg scan_box=774,1459,1004,1553 size=700x286
2026-12-02 11:32:48 UTC  CROP  P14 P14_c01.jpg scan_box=603,1838,748,1910 size=700x348
2026-12-02 11:32:48 UTC  CROP  P14 P14_c02.jpg scan_box=1036,1841,1248,1912 size=700x234
2026-12-02 11:32:48 UTC  CROP  P15 P15_c01.jpg scan_box=399,1908,480,1969 size=700x527
2026-12-02 11:32:49 UTC  CROP  P16 P16_c01.jpg scan_box=483,1903,600,1965 size=700x371
2026-12-02 11:32:49 UTC  CROP  P18 P18_c01.jpg scan_box=1188,1906,1337,1967 size=700x287
2026-12-02 11:34:15 UTC  READINGS  places=11 letters=22 seen_sha256=3ca900cd221f254e548965e4304e73283cb2a961cee1acfb3fe6f5050af07611
2026-12-02 11:35:21 UTC  CROP  X01 X01_c01.jpg scan_box=524,678,633,758 size=700x514 on=G01
2026-12-02 11:35:21 UTC  CROP  P14 P14_c03.jpg scan_box=850,1859,969,1930 size=700x418
2026-12-02 11:35:21 UTC  CROP  X02 X02_c01.jpg scan_box=486,1904,608,1967 size=700x361 on=G04
2026-12-02 11:37:31 UTC  APPLY  places=11 changed=3 page_sha256=3b7147065a3be14eac2ce9c2103173c17a0705a2f7b7b17568a46bb46e98155e answers_sha256=b14abae7fb9e07753ec9a19d4c0a905c9f66c4a7ca08674f8b75acf4c7abcb87 unknown_commands=1
2026-12-02 11:37:31 UTC  DONE  all conditions hold
2026-12-02 11:38:01 UTC  DONE  all conditions hold
2026-12-02 11:39:16 UTC  DONE  all conditions hold
2026-12-02 11:43:38 UTC  APPLY  places=11 changed=4 page_sha256=cdc8b7d776bd70053cac7eecd19de91e9609b6d6e0380f8a38dfdedf897e9644 answers_sha256=1274ec1dc70d2fc136a51026c36f7ab3a6b3157e3fa9bba0f14528312fffaa2d unknown_commands=1
2026-12-02 11:43:38 UTC  DONE  all conditions hold
2026-12-02 12:06:59 UTC  DONE  all conditions hold
```
