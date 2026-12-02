# How the run worked: Q121_09_121_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_09_121_068

Page: cote 121, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:26 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=10
2026-12-02 08:51:24 UTC  CROP  P01 P01_c01.jpg scan_box=163,63,508,336 size=700x554 on=page.jpg
2026-12-02 08:51:24 UTC  CROP  P02 P02_c01.jpg scan_box=228,387,566,465 size=700x162 on=G01
2026-12-02 08:51:24 UTC  CROP  P02 P02_c02.jpg scan_box=613,367,817,437 size=700x240 on=G01
2026-12-02 08:51:24 UTC  CROP  P03 P03_c01.jpg scan_box=269,484,547,588 size=700x262 on=G01
2026-12-02 08:51:24 UTC  CROP  P03 P03_c02.jpg scan_box=547,462,786,583 size=700x354 on=G01
2026-12-02 08:51:24 UTC  CROP  P04 P04_c01.jpg scan_box=256,661,512,751 size=700x246 on=G02
2026-12-02 08:51:25 UTC  CROP  P05 P05_c01.jpg scan_box=313,741,620,817 size=700x173 on=G02
2026-12-02 08:51:25 UTC  CROP  P06 P06_c01.jpg scan_box=306,847,549,939 size=700x265 on=G02
2026-12-02 08:51:25 UTC  CROP  P07 P07_c01.jpg scan_box=308,941,556,1028 size=700x246 on=G02
2026-12-02 08:51:25 UTC  CROP  P07 P07_c02.jpg scan_box=569,931,817,1087 size=700x440 on=G02
2026-12-02 08:51:25 UTC  CROP  P08 P08_c01.jpg scan_box=395,1078,544,1211 size=700x625 on=G02
2026-12-02 08:51:25 UTC  CROP  P09 P09_c01.jpg scan_box=184,1289,505,1378 size=700x194 on=G03
2026-12-02 08:51:26 UTC  CROP  P10 P10_c01.jpg scan_box=217,1416,492,1653 size=700x603 on=G03
2026-12-02 08:51:26 UTC  CROP  P10 P10_c02.jpg scan_box=660,1423,958,1622 size=700x467 on=G03
2026-12-02 08:51:26 UTC  CROP  P10 P10_c03.jpg scan_box=611,1591,819,1663 size=700x242 on=G03
2026-12-02 08:52:29 UTC  READINGS  places=10 letters=20 seen_sha256=13a031d107f0533f25e13fbd81fd3fce7c79284060ea0059f1ed9b7fb5ea233a
2026-12-02 08:54:02 UTC  APPLY  places=10 changed=4 page_sha256=d948ccdfd5909e9d64321c11f5fe766229d1014b4de12ed54361a45fc885a40c answers_sha256=5aa94879118b50ff758691301c5db507a0b3117af782d4602dd04c7fe0cd8e0f unknown_commands=0
2026-12-02 08:54:02 UTC  DONE  all conditions hold
2026-12-02 09:12:46 UTC  DONE  all conditions hold
```
