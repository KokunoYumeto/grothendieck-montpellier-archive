# How the run worked: Q158_13_158_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_13_158_075

Page: cote 158, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:28:14 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=12
2026-12-02 19:29:26 UTC  CROP  P01 P01_c01.jpg scan_box=650,225,992,351 size=700x258
2026-12-02 19:29:27 UTC  CROP  P02 P02_c01.jpg scan_box=956,351,1170,432 size=700x265
2026-12-02 19:29:27 UTC  CROP  P02 P02_c02.jpg scan_box=661,388,836,449 size=700x244
2026-12-02 19:29:28 UTC  CROP  P03 P03_c01.jpg scan_box=461,894,749,1049 size=700x377 on=G02
2026-12-02 19:29:29 UTC  CROP  P03 P03_c02.jpg scan_box=912,832,1195,977 size=700x359 on=G02
2026-12-02 19:29:29 UTC  CROP  P04 P04_c01.jpg scan_box=1084,1225,1215,1355 size=700x695
2026-12-02 19:29:30 UTC  CROP  P05 P05_c01.jpg scan_box=914,1401,1041,1538 size=649x700
2026-12-02 19:29:31 UTC  CROP  P07 P07_c01.jpg scan_box=314,1797,493,1921 size=700x485
2026-12-02 19:29:31 UTC  CROP  P07 P07_c02.jpg scan_box=653,1776,957,1956 size=700x414
2026-12-02 19:29:32 UTC  CROP  P08 P08_c01.jpg scan_box=1248,1929,1505,2037 size=700x294
2026-12-02 19:29:32 UTC  CROP  P09 P09_c01.jpg scan_box=1120,2062,1273,2154 size=700x421
2026-12-02 19:29:33 UTC  CROP  P10 P10_c01.jpg scan_box=1362,2051,1562,2159 size=700x378
2026-12-02 19:29:34 UTC  CROP  P11 P11_c01.jpg scan_box=749,2157,909,2249 size=700x402
2026-12-02 19:29:34 UTC  CROP  P12 P12_c01.jpg scan_box=654,2266,800,2339 size=700x350
2026-12-02 19:30:12 UTC  READINGS  places=11 letters=22 seen_sha256=81554e3342eb9e4dbe4d3101c56055a7e17c406b8c26f598cee12589ddad8d80
2026-12-02 19:31:23 UTC  CROP  P01 P01_c02.jpg scan_box=656,241,834,346 size=700x413
2026-12-02 19:31:24 UTC  CROP  P04 P04_c02.jpg scan_box=1084,1041,1199,1158 size=688x700
2026-12-02 19:31:25 UTC  CROP  P12 P12_c02.jpg scan_box=287,2215,417,2294 size=700x425
2026-12-02 19:32:24 UTC  APPLY  places=11 changed=3 page_sha256=7f257d3d3f74c36d4bdd9ca29c0d82c3a7b6b30e972401ddd4207ba249486697 answers_sha256=0c6d0f02e928eb9b950550605eb028d50d8a2ec0566ee7375c91c587c976c641 unknown_commands=0
2026-12-02 19:32:25 UTC  DONE  all conditions hold
2026-12-02 19:43:58 UTC  DONE  all conditions hold
```
