# How the run worked: Q130_04_130_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_04_130_030

Page: cote 130, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:02 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=16
2026-12-02 12:41:28 UTC  CROP  P02 P02_c01.jpg scan_box=440,329,683,424 size=700x274
2026-12-02 12:41:28 UTC  CROP  P03 P03_c01.jpg scan_box=1146,333,1263,399 size=700x395
2026-12-02 12:41:28 UTC  CROP  P04 P04_c01.jpg scan_box=1858,317,2031,381 size=700x259
2026-12-02 12:41:28 UTC  CROP  P08 P08_c01.jpg scan_box=876,557,1257,680 size=700x226
2026-12-02 12:41:29 UTC  CROP  P08 P08_c02.jpg scan_box=1424,517,1863,654 size=700x218
2026-12-02 12:41:29 UTC  CROP  P09 P09_c01.jpg scan_box=1114,675,1446,789 size=700x240
2026-12-02 12:41:29 UTC  CROP  P13 P13_c01.jpg scan_box=1609,894,1779,974 size=700x329
2026-12-02 12:41:29 UTC  CROP  P15 P15_c01.jpg scan_box=1226,1028,1362,1112 size=700x432
2026-12-02 12:41:30 UTC  CROP  P16 P16_c01.jpg scan_box=571,1364,933,1556 size=700x371
2026-12-02 12:41:30 UTC  CROP  P16 P16_c02.jpg scan_box=1067,1244,1509,1353 size=700x173
2026-12-02 12:41:30 UTC  CROP  P17 P17_c01.jpg scan_box=1420,167,2110,278 size=700x113 on=page.jpg
2026-12-02 12:41:30 UTC  CROP  P18 P18_c01.jpg scan_box=1619,1217,2033,1541 size=700x548 on=G03
2026-12-02 12:43:07 UTC  READINGS  places=10 letters=17 seen_sha256=bd53f7cfd302aca992ff4549c1c5d1c59bca28c12b74d9ef95f6feb0c8de2e8c
2026-12-02 12:45:06 UTC  APPLY  places=10 changed=5 page_sha256=665c7c901cc832abe425827240bfa39177404b97e000390ae4e7e9cb11302e0a answers_sha256=f5cc6d7af08c3e38bd12a9624a2894180045abb7519ce22deff037db64ea95f8 unknown_commands=0
2026-12-02 12:45:06 UTC  DONE  all conditions hold
2026-12-02 12:55:55 UTC  DONE  all conditions hold
```
