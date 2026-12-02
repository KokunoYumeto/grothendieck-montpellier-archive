# How the run worked: Q128_04_128_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_04_128_020

Page: cote 128, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:19:10 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=20
2026-12-02 19:20:30 UTC  CROP  P06 P06_c01.jpg scan_box=1094,246,1496,345 size=700x172
2026-12-02 19:20:30 UTC  CROP  P09 P09_c01.jpg scan_box=1475,795,1540,880 size=535x700
2026-12-02 19:20:31 UTC  CROP  P17 P17_c01.jpg scan_box=872,1343,1191,1443 size=700x219
2026-12-02 19:20:31 UTC  CROP  P17 P17_c02.jpg scan_box=1340,1326,1688,1442 size=700x233
2026-12-02 19:20:31 UTC  CROP  P18 P18_c01.jpg scan_box=603,1588,751,1696 size=700x511
2026-12-02 19:20:31 UTC  CROP  P18 P18_c02.jpg scan_box=1172,1586,1413,1692 size=700x308
2026-12-02 19:20:32 UTC  CROP  P19 P19_c01.jpg scan_box=898,1707,1210,1814 size=700x240
2026-12-02 19:20:32 UTC  CROP  P01 P01_c01.jpg scan_box=206,35,448,164 size=700x373 on=G01
2026-12-02 19:20:32 UTC  CROP  P03 P03_c01.jpg scan_box=347,167,578,247 size=700x242 on=G01
2026-12-02 19:21:42 UTC  READINGS  places=6 letters=12 seen_sha256=8e4c74d988685950176ed0cb29917a03d6f7df2ad19b7f6bbd0955729fc5f529
2026-12-02 19:22:56 UTC  CROP  P18 P18_c03.jpg scan_box=898,1598,1052,1691 size=700x423
2026-12-02 19:24:27 UTC  CROP  X01 X01_c01.jpg scan_box=1108,1032,1326,1139 size=700x344 on=G02
2026-12-02 19:25:30 UTC  APPLY  places=6 changed=4 page_sha256=88faec9e637fdf93c6fce5c48e8afe2f2703279add7d2f4b1e8778c2e546969b answers_sha256=91c0d753bc58ce8de14735e6d4788d9ea4389217387fcdb69d296c15e342ac5d unknown_commands=0
2026-12-02 19:25:30 UTC  DONE  all conditions hold
2026-12-02 19:36:28 UTC  DONE  all conditions hold
```
