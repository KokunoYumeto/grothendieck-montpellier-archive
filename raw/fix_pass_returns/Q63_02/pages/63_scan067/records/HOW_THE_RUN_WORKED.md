# How the run worked: Q63_02_63_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_02_63_067

Page: cote 63, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 13:46:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |

| decided by | places |
|---|---|
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:07:51 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=9
2026-12-02 13:08:26 UTC  CROP  P01 P01_c01.jpg scan_box=619,154,730,206 size=700x328
2026-12-02 13:08:26 UTC  CROP  P02 P02_c01.jpg scan_box=516,237,869,306 size=700x137
2026-12-02 13:08:26 UTC  CROP  P04 P04_c01.jpg scan_box=519,497,865,620 size=700x249
2026-12-02 13:08:27 UTC  CROP  P05 P05_c01.jpg scan_box=816,628,1094,707 size=700x199
2026-12-02 13:08:27 UTC  CROP  P06 P06_c01.jpg scan_box=512,814,881,908 size=700x178
2026-12-02 13:08:27 UTC  CROP  P06 P06_c02.jpg scan_box=915,808,1537,904 size=700x108
2026-12-02 13:08:27 UTC  CROP  P08 P08_c01.jpg scan_box=1412,976,1597,1067 size=700x344
2026-12-02 13:08:28 UTC  CROP  P09 P09_c01.jpg scan_box=1392,1076,1498,1161 size=700x561
2026-12-02 13:09:23 UTC  CROP  P08 P08_c02.jpg scan_box=423,743,490,811 size=690x700
2026-12-02 13:09:23 UTC  CROP  P09 P09_c02.jpg scan_box=587,1012,705,1077 size=700x386
2026-12-02 13:09:24 UTC  CROP  P06 P06_c03.jpg scan_box=919,820,1129,892 size=700x240
2026-12-02 13:10:12 UTC  READINGS  places=7 letters=10 seen_sha256=9c4475d056e812c5d1dd280ceb3fda67fbf2d37514831696b7267d3afdc9ab55
2026-12-02 13:11:02 UTC  CROP  X01 X01_c01.jpg scan_box=486,986,913,1235 size=700x408 on=G02
2026-12-02 13:11:43 UTC  APPLY  places=7 changed=6 page_sha256=b519b90ea90e3a18ca6c7ad7976f5062d92d035f00dfe3c0db5092241d102821 answers_sha256=88b2885e8bb31033369e9b2c098770b0696dcb41b4292ac9a4e727ad73103745 unknown_commands=0
2026-12-02 13:11:43 UTC  DONE  all conditions hold
2026-12-02 13:46:45 UTC  DONE  all conditions hold
```
