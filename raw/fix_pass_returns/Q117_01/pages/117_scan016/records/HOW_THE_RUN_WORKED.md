# How the run worked: Q117_01_117_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_01_117_016

Page: cote 117, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:07:27 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=19
2026-12-02 13:08:22 UTC  CROP  P04 P04_c01.jpg scan_box=706,707,1010,923 size=700x497
2026-12-02 13:08:22 UTC  CROP  P05 P05_c01.jpg scan_box=270,964,380,1047 size=700x528
2026-12-02 13:08:22 UTC  CROP  P07 P07_c01.jpg scan_box=284,1096,558,1227 size=700x335
2026-12-02 13:08:23 UTC  CROP  P07 P07_c02.jpg scan_box=558,1084,796,1202 size=700x347
2026-12-02 13:08:23 UTC  CROP  P08 P08_c01.jpg scan_box=799,1035,1156,1169 size=700x263
2026-12-02 13:08:23 UTC  CROP  P09 P09_c01.jpg scan_box=355,1257,678,1366 size=700x236
2026-12-02 13:08:23 UTC  CROP  P12 P12_c01.jpg scan_box=1368,1510,1655,1630 size=700x293
2026-12-02 13:08:23 UTC  CROP  P15 P15_c01.jpg scan_box=1053,1836,1230,1965 size=700x510
2026-12-02 13:08:24 UTC  CROP  P16 P16_c01.jpg scan_box=262,1939,784,2054 size=700x154
2026-12-02 13:08:24 UTC  CROP  P17 P17_c01.jpg scan_box=1111,1969,1298,2064 size=700x356
2026-12-02 13:08:24 UTC  CROP  P18 P18_c01.jpg scan_box=450,2138,644,2243 size=700x379
2026-12-02 13:08:24 UTC  CROP  P19 P19_c01.jpg scan_box=788,2208,1032,2312 size=700x298
2026-12-02 13:09:34 UTC  CROP  P19 P19_c02.jpg scan_box=929,2207,1011,2295 size=652x700
2026-12-02 13:09:34 UTC  CROP  P16 P16_c02.jpg scan_box=663,1933,784,2027 size=700x544
2026-12-02 13:09:35 UTC  READINGS  places=12 letters=22 seen_sha256=cfefd2c2aa2e7b793b9891ede05cb07254c3fa48a73cddd2dc679566cadeea6c
2026-12-02 13:11:39 UTC  APPLY  places=12 changed=5 page_sha256=68413a2fbe0a32c4d4e6bd8e6bc68d0619f5609b9a5c750a05c153104a7d6c10 answers_sha256=ead6695c8b116d0cd8afc6b97d6a792b2eec7abc67b04f5a88243a3fb945053b unknown_commands=0
2026-12-02 13:11:40 UTC  DONE  all conditions hold
2026-12-02 13:28:07 UTC  DONE  all conditions hold
```
