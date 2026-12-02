# How the run worked: Q85_13_85_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_13_85_071

Page: cote 85, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:55 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=7
2026-12-02 12:43:58 UTC  CROP  P01 P01_c01.jpg scan_box=316,200,622,349 size=700x341
2026-12-02 12:43:58 UTC  CROP  P01 P01_c02.jpg scan_box=924,200,1106,299 size=700x381
2026-12-02 12:43:58 UTC  CROP  P02 P02_c01.jpg scan_box=775,373,947,525 size=700x619
2026-12-02 12:43:58 UTC  CROP  P02 P02_c02.jpg scan_box=716,532,936,689 size=700x500
2026-12-02 12:43:59 UTC  CROP  P03 P03_c01.jpg scan_box=1086,713,1448,837 size=700x240 on=G03
2026-12-02 12:43:59 UTC  CROP  P04 P04_c01.jpg scan_box=470,958,625,1136 size=610x700
2026-12-02 12:43:59 UTC  CROP  P04 P04_c02.jpg scan_box=677,900,945,1131 size=700x603
2026-12-02 12:43:59 UTC  CROP  P05 P05_c01.jpg scan_box=185,1130,401,1269 size=700x450
2026-12-02 12:43:59 UTC  CROP  P05 P05_c02.jpg scan_box=893,1134,1189,1376 size=700x572
2026-12-02 12:44:00 UTC  CROP  P06 P06_c01.jpg scan_box=741,1421,1237,1569 size=700x209
2026-12-02 12:44:00 UTC  CROP  P06 P06_c02.jpg scan_box=1246,1415,1474,1681 size=600x700
2026-12-02 12:44:00 UTC  CROP  P06 P06_c03.jpg scan_box=1161,1771,1383,1938 size=700x527 on=G05
2026-12-02 12:44:00 UTC  CROP  P07 P07_c01.jpg scan_box=186,1840,383,1971 size=700x465
2026-12-02 12:44:00 UTC  CROP  P07 P07_c02.jpg scan_box=852,1890,1464,2094 size=700x233
2026-12-02 12:44:01 UTC  CROP  P07 P07_c03.jpg scan_box=704,2091,1390,2180 size=700x91
2026-12-02 12:45:04 UTC  READINGS  places=7 letters=14 seen_sha256=9e5aa4b6c99e957ba9cdcd2d4342d6a7e99fa27283277e26d3b2e1d28ebad3e5
2026-12-02 12:46:50 UTC  APPLY  places=7 changed=6 page_sha256=785dc62c7cda9e4a1304f133d3292f74c40e3e7fb40a5a4de737512ab2b2bfe2 answers_sha256=8b03d835ba2581ee089b449ef5e9e52fa32ba0671404e8e22211158e8e4cde9f unknown_commands=0
2026-12-02 12:46:51 UTC  DONE  all conditions hold
2026-12-02 13:03:20 UTC  DONE  all conditions hold
```
