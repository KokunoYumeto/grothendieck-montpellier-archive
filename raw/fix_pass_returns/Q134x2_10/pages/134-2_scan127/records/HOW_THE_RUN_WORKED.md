# How the run worked: Q134x2_10_134-2_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_10_134-2_127

Page: cote 134-2, scan 127. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 23 |

| decided by | places |
|---|---|
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 9 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 23 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 10 |
| kept, without a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:27 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=23
2026-12-02 13:15:35 UTC  CROP  P02 P02_c01.jpg scan_box=666,259,745,316 size=700x505
2026-12-02 13:15:36 UTC  CROP  P03 P03_c01.jpg scan_box=666,408,716,472 size=547x700
2026-12-02 13:15:36 UTC  CROP  P05 P05_c01.jpg scan_box=527,577,595,651 size=643x700
2026-12-02 13:15:36 UTC  CROP  P07 P07_c01.jpg scan_box=1430,658,1523,719 size=700x459
2026-12-02 13:15:36 UTC  CROP  P11 P11_c01.jpg scan_box=775,877,934,940 size=700x277
2026-12-02 13:15:36 UTC  CROP  P13 P13_c01.jpg scan_box=537,980,709,1072 size=700x374
2026-12-02 13:15:37 UTC  CROP  P13 P13_c02.jpg scan_box=842,986,1221,1086 size=700x185 on=page.jpg
2026-12-02 13:15:37 UTC  CROP  P13 P13_c03.jpg scan_box=923,1187,1095,1257 size=700x285
2026-12-02 13:15:37 UTC  CROP  P15 P15_c01.jpg scan_box=1060,1478,1193,1525 size=700x247
2026-12-02 13:15:37 UTC  CROP  P19 P19_c01.jpg scan_box=546,1816,680,1870 size=700x282
2026-12-02 13:17:38 UTC  READINGS  places=23 letters=46 seen_sha256=40f5d18b1fb27bb4acf127b6d83b1b8f7b28c6671b31979786f1c845f166bec6
2026-12-02 13:19:19 UTC  CROP  P09 P09_c01.jpg scan_box=298,771,797,833 size=700x87
2026-12-02 13:19:20 UTC  CROP  P12 P12_c01.jpg scan_box=821,928,918,987 size=700x426
2026-12-02 13:21:10 UTC  APPLY  places=23 changed=0 page_sha256=1c56f40dafd34db173ad549fd69a5c4f1637a1329df1e5c126d9e5b6a9dc4cd8 answers_sha256=c085af7c926940923b97de0f20f950f2b8b6cbea55f135da050b627d68556a9a unknown_commands=0
2026-12-02 13:21:10 UTC  DONE  all conditions hold
2026-12-02 13:23:57 UTC  DONE  all conditions hold
```
