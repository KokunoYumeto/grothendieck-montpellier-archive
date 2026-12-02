# How the run worked: Q58_03_58_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_03_58_058

Page: cote 58, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:52 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=3
2026-12-02 12:03:30 UTC  CROP  P01 P01_c01.jpg scan_box=293,19,918,194 size=700x196 on=page.jpg
2026-12-02 12:03:31 UTC  CROP  P01 P01_c02.jpg scan_box=316,198,869,328 size=700x165 on=page.jpg
2026-12-02 12:03:31 UTC  CROP  P02 P02_c01.jpg scan_box=331,449,1010,571 size=700x126 on=page.jpg
2026-12-02 12:03:31 UTC  CROP  P02 P02_c02.jpg scan_box=735,752,1152,845 size=700x156 on=G03
2026-12-02 12:03:32 UTC  CROP  P03 P03_c01.jpg scan_box=445,1127,1063,1291 size=700x186 on=page.jpg
2026-12-02 12:03:32 UTC  CROP  P03 P03_c02.jpg scan_box=1093,1127,1665,1356 size=700x280 on=page.jpg
2026-12-02 12:03:33 UTC  CROP  P04 P04_c01.jpg scan_box=148,1199,381,1455 size=637x700 on=page.jpg
2026-12-02 12:03:33 UTC  CROP  P05 P05_c01.jpg scan_box=50,1682,244,1763 size=700x292 on=G06
2026-12-02 12:03:33 UTC  CROP  P06 P06_c01.jpg scan_box=309,1605,375,1676 size=651x700 on=G06
2026-12-02 12:03:34 UTC  CROP  P07 P07_c01.jpg scan_box=347,1600,414,1672 size=651x700 on=G06
2026-12-02 12:03:34 UTC  CROP  P08 P08_c01.jpg scan_box=537,1788,700,1847 size=700x253 on=G06
2026-12-02 12:03:34 UTC  CROP  P09 P09_c01.jpg scan_box=1239,1788,1360,1865 size=700x445 on=G06
2026-12-02 12:03:34 UTC  CROP  P10 P10_c01.jpg scan_box=755,2011,1221,2105 size=700x141
2026-12-02 12:03:35 UTC  CROP  P12 P12_c01.jpg scan_box=152,1199,392,1451 size=667x700 on=page.jpg
2026-12-02 12:04:42 UTC  CROP  P10 P10_c02.jpg scan_box=1421,1913,1640,2000 size=700x278
2026-12-02 12:05:50 UTC  READINGS  places=11 letters=21 seen_sha256=b634473a07e2813bf8ceb0b59f26ac36be3de50f587aa746c74d7b56dbe3c4a5
2026-12-02 12:11:58 UTC  APPLY  places=11 changed=5 page_sha256=9b0a02da71f0cf51d81575815785fed273aba4d37036b0cd66692d0aaf2d78a5 answers_sha256=0c1f902cc7d1fcf522c8ede3bc455bead19437bd6f2ab1b4006c34b603a38592 unknown_commands=0
2026-12-02 12:11:58 UTC  DONE  all conditions hold
2026-12-02 12:14:44 UTC  DONE  all conditions hold
```
