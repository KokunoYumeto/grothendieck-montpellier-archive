# How the run worked: Q75sm_07_75_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q75sm_07_75_019

Page: cote 75, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: X01 (none (G01 x0.93)).

## The log

```
2026-12-02 15:43:11 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=8
2026-12-02 15:44:41 UTC  CROP  P01 P01_c01.jpg scan_box=1558,175,1645,262 size=700x700
2026-12-02 15:44:41 UTC  CROP  P02 P02_c01.jpg scan_box=599,206,821,312 size=700x334
2026-12-02 15:44:42 UTC  CROP  P03 P03_c01.jpg scan_box=1325,253,1435,341 size=700x560
2026-12-02 15:44:42 UTC  CROP  P05 P05_c01.jpg scan_box=1161,370,1277,447 size=700x465
2026-12-02 15:44:42 UTC  CROP  P06 P06_c01.jpg scan_box=1426,362,1531,459 size=700x647
2026-12-02 15:44:42 UTC  CROP  P08 P08_c01.jpg scan_box=1106,783,1614,1193 size=700x565
2026-12-02 15:44:42 UTC  CROP  P08 P08_c02.jpg scan_box=1030,1810,1681,2141 size=700x356
2026-12-02 15:44:42 UTC  CROP  P08 P08_c03.jpg scan_box=538,1206,1297,1452 size=700x227
2026-12-02 15:44:42 UTC  CROP  P10 P10_c01.jpg scan_box=161,1815,509,2044 size=700x461
2026-12-02 15:45:58 UTC  READINGS  places=7 letters=10 seen_sha256=51b1a09addb00dd7dc04248ce2f68923fc2e000567632b2f7d969b1d4864409f
2026-12-02 15:48:11 UTC  APPLY  places=7 changed=3 page_sha256=11539c3f2450ec87d4ab471c05da7edfbc5849d250b301b436e0bc56877c7774 answers_sha256=3375ddad74de7b8d7f262fd634a51462bf939295d4ed6daa8a190f7f31dca84f unknown_commands=0
2026-12-02 15:48:11 UTC  DONE  all conditions hold
```
