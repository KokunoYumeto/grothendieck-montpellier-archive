# How the run worked: Q18_02_18_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_02_18_043

Page: cote 18, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 13:10:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:31 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=9
2026-12-02 12:26:16 UTC  CROP  P01 P01_c01.jpg scan_box=276,94,402,176 size=700x456
2026-12-02 12:26:17 UTC  CROP  P02 P02_c01.jpg scan_box=1170,98,1534,175 size=700x148
2026-12-02 12:26:17 UTC  CROP  P02 P02_c02.jpg scan_box=1097,216,1713,283 size=700x76
2026-12-02 12:26:17 UTC  CROP  P04 P04_c01.jpg scan_box=536,262,654,337 size=700x445
2026-12-02 12:26:17 UTC  CROP  P06 P06_c01.jpg scan_box=997,368,1390,458 size=700x160
2026-12-02 12:26:17 UTC  CROP  P07 P07_c01.jpg scan_box=1413,367,1712,456 size=700x208
2026-12-02 12:26:18 UTC  CROP  P08 P08_c01.jpg scan_box=1077,680,1174,728 size=700x346
2026-12-02 12:26:18 UTC  CROP  P09 P09_c01.jpg scan_box=1175,668,1285,746 size=700x496
2026-12-02 12:27:23 UTC  READINGS  places=8 letters=15 seen_sha256=2ea50b84f7d2b8501e5c0d25d8a8ffdd2722cfb4dc1b89c3bbedaaf2fd930933
2026-12-02 12:28:14 UTC  CROP  P02 P02_c03.jpg scan_box=1167,170,1712,323 size=700x197
2026-12-02 12:29:14 UTC  CROP  X01 X01_c01.jpg scan_box=1000,370,1713,465 size=700x93 on=G01
2026-12-02 12:36:41 UTC  APPLY  places=8 changed=5 page_sha256=0b38c025f1c76627905e05917e0ce2f9135162afe785ed23360dcbfa3040eabb answers_sha256=96d5b0bc698a69773ae30e9d420c298e28709f799b20e0cb47ca6a1070aeaa4c unknown_commands=0
2026-12-02 12:36:41 UTC  DONE  all conditions hold
2026-12-02 13:10:08 UTC  DONE  all conditions hold
```
