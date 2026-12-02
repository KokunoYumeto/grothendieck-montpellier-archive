# How the run worked: Q91_05_91_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_05_91_036

Page: cote 91, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:08 UTC.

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
| a letter | 11 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:36 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=18
2026-12-02 11:48:44 UTC  CROP  P02 P02_c01.jpg scan_box=941,275,1181,360 size=700x248
2026-12-02 11:48:44 UTC  CROP  P03 P03_c01.jpg scan_box=585,339,725,413 size=700x370
2026-12-02 11:48:44 UTC  CROP  P04 P04_c01.jpg scan_box=1331,361,1463,456 size=700x504
2026-12-02 11:48:44 UTC  CROP  P04 P04_c02.jpg scan_box=1461,370,1607,471 size=700x484
2026-12-02 11:48:44 UTC  CROP  P05 P05_c01.jpg scan_box=417,430,600,512 size=700x314
2026-12-02 11:48:44 UTC  CROP  P06 P06_c01.jpg scan_box=808,413,1081,506 size=700x238
2026-12-02 11:48:45 UTC  CROP  P07 P07_c01.jpg scan_box=1293,444,1482,536 size=700x341
2026-12-02 11:48:45 UTC  CROP  P08 P08_c01.jpg scan_box=314,576,1139,635 size=700x50
2026-12-02 11:48:45 UTC  CROP  P10 P10_c01.jpg scan_box=1106,619,1286,704 size=700x331
2026-12-02 11:48:45 UTC  CROP  P12 P12_c01.jpg scan_box=1212,755,1532,831 size=700x166
2026-12-02 11:48:45 UTC  CROP  P15 P15_c01.jpg scan_box=636,1039,915,1161 size=700x306
2026-12-02 11:48:45 UTC  CROP  P15 P15_c02.jpg scan_box=915,1042,1142,1151 size=700x336
2026-12-02 11:48:45 UTC  CROP  P18 P18_c01.jpg scan_box=271,1378,500,1546 size=700x514 on=page.jpg
2026-12-02 11:48:46 UTC  CROP  P19 P19_c01.jpg scan_box=19,294,313,519 size=700x536 on=page.jpg
2026-12-02 11:48:46 UTC  CROP  P20 P20_c01.jpg scan_box=22,362,336,508 size=700x325 on=page.jpg
2026-12-02 11:49:56 UTC  CROP  P08 P08_c02.jpg scan_box=891,577,1132,633 size=700x163
2026-12-02 11:49:56 UTC  CROP  P15 P15_c03.jpg scan_box=1154,1045,1330,1165 size=700x477
2026-12-02 11:49:56 UTC  CROP  P19 P19_c02.jpg scan_box=263,1023,535,1363 size=560x700 on=page.jpg
2026-12-02 11:50:52 UTC  READINGS  places=17 letters=33 seen_sha256=ffe4f241a80f146e69578c7807d135f5d1f62a4eced385dc898a46dfec713d71
2026-12-02 11:53:20 UTC  CROP  X01 X01_c01.jpg scan_box=285,1025,556,1157 size=700x341 on=G03
2026-12-02 11:54:48 UTC  APPLY  places=17 changed=7 page_sha256=c1f4489fb34cef2a93b1f20f4a468e3ae1c8814ed0e4e29238e65af53938a992 answers_sha256=07823a095652ad1d8626093498979865cf6d102879501c70b13c40670760bcc5 unknown_commands=0
2026-12-02 11:54:48 UTC  DONE  all conditions hold
2026-12-02 12:18:08 UTC  DONE  all conditions hold
```
