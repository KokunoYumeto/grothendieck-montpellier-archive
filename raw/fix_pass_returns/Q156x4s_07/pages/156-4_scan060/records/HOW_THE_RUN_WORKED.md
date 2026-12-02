# How the run worked: Q156x4s_07_156-4_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_07_156-4_060

Page: cote 156-4, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:54 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=22
2026-12-02 15:43:57 UTC  CROP  P01 P01_c01.jpg scan_box=572,63,842,158 size=700x246
2026-12-02 15:43:57 UTC  CROP  P02 P02_c01.jpg scan_box=267,173,416,267 size=700x442
2026-12-02 15:43:57 UTC  CROP  P09 P09_c01.jpg scan_box=1299,590,1657,670 size=700x156
2026-12-02 15:43:57 UTC  CROP  P10 P10_c01.jpg scan_box=1173,711,1615,796 size=700x135
2026-12-02 15:43:57 UTC  CROP  P11 P11_c01.jpg scan_box=1043,949,1611,1077 size=700x158
2026-12-02 15:43:58 UTC  CROP  P12 P12_c01.jpg scan_box=272,1144,517,1230 size=700x246
2026-12-02 15:43:58 UTC  CROP  P16 P16_c01.jpg scan_box=504,1314,1046,1424 size=700x142
2026-12-02 15:43:58 UTC  CROP  P17 P17_c01.jpg scan_box=909,1563,1307,1694 size=700x230
2026-12-02 15:43:58 UTC  CROP  P18 P18_c01.jpg scan_box=276,1680,1148,1858 size=700x143 on=G03
2026-12-02 15:43:58 UTC  CROP  P19 P19_c01.jpg scan_box=1011,1745,1247,1857 size=700x332
2026-12-02 15:43:58 UTC  CROP  P22 P22_c01.jpg scan_box=288,2209,1215,2305 size=700x72
2026-12-02 15:43:59 UTC  CROP  X01 X01_c01.jpg scan_box=1287,1187,1472,1316 size=700x488 on=G03
2026-12-02 15:43:59 UTC  CROP  P09 P09_c02.jpg scan_box=277,653,558,739 size=700x214 on=G02
2026-12-02 15:44:33 UTC  CROP  X02 X02_c01.jpg scan_box=285,1406,868,1513 size=700x128 on=G04
2026-12-02 15:45:07 UTC  READINGS  places=11 letters=15 seen_sha256=9f64e6eb1b3d0b1a61f2aab517669380ac4c9c2f766ec41da4685ae4d22c355f
2026-12-02 15:46:46 UTC  APPLY  places=11 changed=10 page_sha256=bc69f610d9d8fb8f2752ce787e012e73d4282286b580ec0c9c4d6aba78320ef7 answers_sha256=6c55fa023c0588665157031264dcaa10d002615de24a2790b5f5c101372b67ad unknown_commands=0
2026-12-02 15:46:46 UTC  DONE  all conditions hold
```
