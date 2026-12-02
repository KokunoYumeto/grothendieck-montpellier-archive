# How the run worked: Q86_04_86_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_04_86_022

Page: cote 86, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:57:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:26:59 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=17
2026-12-02 13:28:01 UTC  CROP  P01 P01_c01.jpg scan_box=232,40,528,146 size=700x251
2026-12-02 13:28:01 UTC  CROP  P02 P02_c01.jpg scan_box=690,140,1049,213 size=700x142
2026-12-02 13:28:01 UTC  CROP  P05 P05_c01.jpg scan_box=900,284,1155,364 size=700x220
2026-12-02 13:28:01 UTC  CROP  P06 P06_c01.jpg scan_box=1248,410,1408,513 size=700x451
2026-12-02 13:28:01 UTC  CROP  P07 P07_c01.jpg scan_box=1243,528,1418,615 size=700x348
2026-12-02 13:28:02 UTC  CROP  P09 P09_c01.jpg scan_box=509,1067,640,1119 size=700x278
2026-12-02 13:28:02 UTC  CROP  P10 P10_c01.jpg scan_box=929,1192,1055,1290 size=700x544
2026-12-02 13:29:32 UTC  CROP  P06 P06_c02.jpg scan_box=243,555,508,641 size=700x227
2026-12-02 13:29:53 UTC  READINGS  places=7 letters=14 seen_sha256=f1b846589f6b39a67eead0db0d46219a8cdc8af8b1a24267ca375fd77740e49a
2026-12-02 13:32:32 UTC  CROP  X01 X01_c01.jpg scan_box=237,241,393,334 size=700x417 on=G01
2026-12-02 13:34:25 UTC  READINGS  places=7 letters=14 seen_sha256=10322f6f2957d3c497930783203ccc5ace50d3bbd1d6ebbb03f0686b1636d73c
2026-12-02 13:34:25 UTC  APPLY  places=7 changed=5 page_sha256=9aa060cddbcbca4826d1e8f94a2ad69cf717f0da6ae4b777ca0d6145651f7455 answers_sha256=87dcb238af38a5f4e55281a313b21fa5969e166a56a2eb4984b21849f2e63893 unknown_commands=0
2026-12-02 13:34:25 UTC  DONE  all conditions hold
2026-12-02 13:57:13 UTC  DONE  all conditions hold
```
