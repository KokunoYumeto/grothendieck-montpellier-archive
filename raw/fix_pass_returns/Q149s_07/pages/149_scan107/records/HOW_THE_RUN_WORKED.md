# How the run worked: Q149s_07_149_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_07_149_107

Page: cote 149, scan 107. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| PLAIN | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:00 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=12
2026-12-02 15:49:06 UTC  CROP  P02 P02_c01.jpg scan_box=484,339,559,448 size=482x700
2026-12-02 15:49:06 UTC  CROP  P03 P03_c01.jpg scan_box=470,462,689,563 size=700x323
2026-12-02 15:49:06 UTC  CROP  P04 P04_c01.jpg scan_box=824,463,891,554 size=515x700
2026-12-02 15:49:07 UTC  CROP  P05 P05_c01.jpg scan_box=536,691,651,832 size=571x700
2026-12-02 15:49:07 UTC  CROP  P06 P06_c01.jpg scan_box=1113,695,1226,820 size=633x700
2026-12-02 15:49:07 UTC  CROP  P07 P07_c01.jpg scan_box=675,1095,941,1186 size=700x239
2026-12-02 15:49:07 UTC  CROP  P08 P08_c01.jpg scan_box=860,1173,1178,1294 size=700x266
2026-12-02 15:49:07 UTC  CROP  P11 P11_c01.jpg scan_box=523,2252,668,2343 size=700x439
2026-12-02 15:49:07 UTC  CROP  P14 P14_c01.jpg scan_box=850,30,922,85 size=700x535 on=G01
2026-12-02 15:49:08 UTC  CROP  X01 X01_c01.jpg scan_box=1141,2224,1230,2321 size=642x700 on=G04
2026-12-02 15:50:12 UTC  READINGS  places=9 letters=16 seen_sha256=0c5558d93cc9f61d510dbde295ba4fc3f9f3a9ab1536c17631588d15ee8747d6
2026-12-02 15:51:53 UTC  APPLY  places=9 changed=2 page_sha256=a0814c5de4f6c59c9974f5903cf7130923710b510ab5c80b7dc7a071bedaf00a answers_sha256=a66c563b109f170bf1617444fa736f8bad023e73bd9b580d79286d7fee1034f7 unknown_commands=0
2026-12-02 15:51:53 UTC  DONE  all conditions hold
```
