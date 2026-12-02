# How the run worked: Q93_06_93_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_06_93_169

Page: cote 93, scan 169. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:18 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=16
2026-12-02 11:35:10 UTC  CROP  P02 P02_c01.jpg scan_box=581,342,701,413 size=700x414
2026-12-02 11:35:10 UTC  CROP  P04 P04_c01.jpg scan_box=627,443,819,527 size=700x306
2026-12-02 11:35:10 UTC  CROP  P04 P04_c02.jpg scan_box=1081,436,1389,514 size=700x177
2026-12-02 11:35:11 UTC  CROP  P04 P04_c03.jpg scan_box=735,548,1081,628 size=700x162
2026-12-02 11:35:11 UTC  CROP  P05 P05_c01.jpg scan_box=830,728,1148,790 size=700x136
2026-12-02 11:35:11 UTC  CROP  P08 P08_c01.jpg scan_box=655,1013,915,1150 size=700x369
2026-12-02 11:35:11 UTC  CROP  P08 P08_c02.jpg scan_box=975,1000,1270,1118 size=700x280
2026-12-02 11:35:11 UTC  CROP  P08 P08_c03.jpg scan_box=1265,968,1495,1093 size=700x380
2026-12-02 11:35:11 UTC  CROP  P09 P09_c01.jpg scan_box=607,1155,696,1214 size=700x464
2026-12-02 11:35:12 UTC  CROP  P10 P10_c01.jpg scan_box=704,1147,1075,1219 size=700x136
2026-12-02 11:35:12 UTC  CROP  P10 P10_c02.jpg scan_box=1267,1098,1523,1190 size=700x252
2026-12-02 11:35:12 UTC  CROP  P12 P12_c01.jpg scan_box=600,1346,800,1405 size=700x206
2026-12-02 11:35:12 UTC  CROP  P14 P14_c01.jpg scan_box=567,1475,1173,1602 size=700x147
2026-12-02 11:35:12 UTC  CROP  P16 P16_c01.jpg scan_box=348,1811,651,1909 size=700x226
2026-12-02 11:35:12 UTC  CROP  P16 P16_c02.jpg scan_box=889,1785,1246,1896 size=700x218
2026-12-02 11:41:47 UTC  CROP  P08 P08_c04.jpg scan_box=1179,1052,1250,1102 size=700x493
2026-12-02 11:48:24 UTC  READINGS  places=9 letters=17 seen_sha256=6be131c87e73a67ab623e102248578dcd0bb102d463eb89c7f7ace7b82e4a215
2026-12-02 11:50:25 UTC  APPLY  places=9 changed=3 page_sha256=1327a854ba6f01526e81c0625ac7cf65124ee27b74ab61fcba722c779398382b answers_sha256=30a9e730d9facdff398f018e3413791d0fa28ca44f3e95c44deb54fae2f3e39c unknown_commands=0
2026-12-02 11:50:25 UTC  DONE  all conditions hold
2026-12-02 12:19:41 UTC  DONE  all conditions hold
2026-12-02 12:20:49 UTC  DONE  all conditions hold
```
