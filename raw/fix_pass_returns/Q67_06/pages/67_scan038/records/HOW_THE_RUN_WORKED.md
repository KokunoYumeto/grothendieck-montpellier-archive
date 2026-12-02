# How the run worked: Q67_06_67_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_06_67_038

Page: cote 67, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:56:07 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=22
2026-12-02 11:57:29 UTC  CROP  P01 P01_c01.jpg scan_box=204,313,505,433 size=700x279
2026-12-02 11:57:30 UTC  CROP  P02 P02_c01.jpg scan_box=1469,263,1932,389 size=700x190
2026-12-02 11:57:30 UTC  CROP  P04 P04_c01.jpg scan_box=1726,363,2220,545 size=700x258 on=page.jpg
2026-12-02 11:57:30 UTC  CROP  P05 P05_c01.jpg scan_box=637,679,1042,763 size=700x145
2026-12-02 11:57:30 UTC  CROP  P05 P05_c02.jpg scan_box=1299,625,1667,734 size=700x207
2026-12-02 11:57:30 UTC  CROP  P06 P06_c01.jpg scan_box=1467,765,1874,848 size=700x143
2026-12-02 11:57:31 UTC  CROP  P07 P07_c01.jpg scan_box=245,1134,640,1233 size=700x175
2026-12-02 11:57:31 UTC  CROP  P09 P09_c01.jpg scan_box=1965,1432,2181,1533 size=700x327
2026-12-02 11:57:31 UTC  CROP  P10 P10_c01.jpg scan_box=714,1622,1110,1713 size=700x161
2026-12-02 11:57:31 UTC  CROP  P11 P11_c01.jpg scan_box=1480,1896,1796,2000 size=700x230
2026-12-02 11:57:32 UTC  CROP  P13 P13_c01.jpg scan_box=279,2034,454,2169 size=700x540
2026-12-02 11:57:32 UTC  CROP  P14 P14_c01.jpg scan_box=783,2052,1062,2175 size=700x309
2026-12-02 11:57:32 UTC  CROP  P15 P15_c01.jpg scan_box=1372,2029,1790,2154 size=700x209
2026-12-02 11:57:32 UTC  CROP  P16 P16_c01.jpg scan_box=662,2171,1143,2294 size=700x179
2026-12-02 11:57:33 UTC  CROP  P19 P19_c01.jpg scan_box=793,2703,959,2807 size=700x439
2026-12-02 11:57:33 UTC  CROP  P21 P21_c01.jpg scan_box=1485,2676,1931,2812 size=700x213
2026-12-02 11:57:33 UTC  CROP  P23 P23_c01.jpg scan_box=26,2228,577,2571 size=700x436 on=G05
2026-12-02 11:59:02 UTC  READINGS  places=16 letters=32 seen_sha256=6364ba767eb689855e9d226f664561ed2bd6d32e8893074a50e2e99d3466a1cc
2026-12-02 12:00:08 UTC  CROP  P23 P23_c02.jpg scan_box=253,2144,583,2333 size=700x401 on=G05
2026-12-02 12:00:08 UTC  CROP  X01 X01_c01.jpg scan_box=145,872,742,1012 size=700x164 on=page.jpg
2026-12-02 12:03:07 UTC  APPLY  places=16 changed=7 page_sha256=b12d610f74eda5031082b97e4b77682ba60d4d7ad05179082235cd7de13e0827 answers_sha256=0a1f33cf4ea242245985d5edb06bc4e3e3b316b33a939de848af2911ad4cdc24 unknown_commands=0
2026-12-02 12:03:07 UTC  DONE  all conditions hold
2026-12-02 12:05:34 UTC  APPLY  places=16 changed=7 page_sha256=b12d610f74eda5031082b97e4b77682ba60d4d7ad05179082235cd7de13e0827 answers_sha256=4d06e33a59735f723bde66c4f21abaa695f66addb3fe84901e81a859d95d91fd unknown_commands=0
2026-12-02 12:05:35 UTC  DONE  all conditions hold
2026-12-02 12:09:49 UTC  DONE  all conditions hold
2026-12-02 12:14:13 UTC  DONE  all conditions hold
```
