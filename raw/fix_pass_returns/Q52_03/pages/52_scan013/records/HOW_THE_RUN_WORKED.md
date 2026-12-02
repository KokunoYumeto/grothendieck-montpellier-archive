# How the run worked: Q52_03_52_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_03_52_013

Page: cote 52, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:42 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-02 12:25:49 UTC  CROP  P01 P01_c01.jpg scan_box=318,136,473,243 size=700x483
2026-12-02 12:25:49 UTC  CROP  P02 P02_c01.jpg scan_box=1199,184,1277,263 size=691x700
2026-12-02 12:25:49 UTC  CROP  P04 P04_c01.jpg scan_box=494,578,564,658 size=612x700
2026-12-02 12:25:50 UTC  CROP  P08 P08_c01.jpg scan_box=593,1034,836,1124 size=700x259
2026-12-02 12:25:50 UTC  CROP  P10 P10_c01.jpg scan_box=1199,1201,1464,1296 size=700x251
2026-12-02 12:25:50 UTC  CROP  P12 P12_c01.jpg scan_box=1043,1466,1193,1552 size=700x401
2026-12-02 12:25:50 UTC  CROP  P13 P13_c01.jpg scan_box=1254,1434,1407,1555 size=700x554
2026-12-02 12:25:51 UTC  CROP  P17 P17_c01.jpg scan_box=1006,1919,1139,2027 size=700x568
2026-12-02 12:25:51 UTC  CROP  P18 P18_c01.jpg scan_box=1333,1956,1389,2027 size=552x700
2026-12-02 12:27:13 UTC  CROP  P04 P04_c02.jpg scan_box=489,578,597,658 size=700x519
2026-12-02 12:28:54 UTC  READINGS  places=10 letters=18 seen_sha256=36c1aa7e17d931d94f1da8e1f862130c4f2fbc9e5e29aaea9f1b816562eb1bb2
2026-12-02 12:32:10 UTC  CROP  P04 P04_c03.jpg scan_box=307,484,488,556 size=700x278
2026-12-02 12:32:10 UTC  CROP  P09 P09_c01.jpg scan_box=1352,1026,1531,1106 size=700x313
2026-12-02 12:34:45 UTC  APPLY  places=10 changed=6 page_sha256=dca8269ee3f4e1a068d5b80748a2c19286cd4e13fa4ab204cd18800b9ef3b155 answers_sha256=d3189d0fa547b373c192bcabc075015b1b6307636ef949372f8c557298cd2dc0 unknown_commands=0
2026-12-02 12:34:45 UTC  DONE  all conditions hold
2026-12-02 12:58:37 UTC  APPLY  places=10 changed=6 page_sha256=dca8269ee3f4e1a068d5b80748a2c19286cd4e13fa4ab204cd18800b9ef3b155 answers_sha256=1ee253355d09544ae3b62d7892009c83b53a3be6be2c3441855c1c45ad2508f9 unknown_commands=0
2026-12-02 12:58:37 UTC  DONE  all conditions hold
2026-12-02 12:59:55 UTC  DONE  all conditions hold
```
