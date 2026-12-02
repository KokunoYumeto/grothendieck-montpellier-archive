# How the run worked: Q67_08_67_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_08_67_044

Page: cote 67, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: P06 (none (G04 x0.65)).

## The log

```
2026-12-02 12:33:16 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=13
2026-12-02 12:33:53 UTC  CROP  P02 P02_c01.jpg scan_box=278,625,670,802 size=700x316
2026-12-02 12:33:53 UTC  CROP  P03 P03_c01.jpg scan_box=283,1620,1016,1724 size=700x99
2026-12-02 12:33:53 UTC  CROP  P05 P05_c01.jpg scan_box=1280,1998,1521,2111 size=700x328
2026-12-02 12:33:53 UTC  CROP  P07 P07_c01.jpg scan_box=1046,2397,1360,2483 size=700x192
2026-12-02 12:33:53 UTC  CROP  P08 P08_c01.jpg scan_box=801,2647,919,2763 size=700x688
2026-12-02 12:33:54 UTC  CROP  P10 P10_c01.jpg scan_box=420,2748,976,2844 size=700x121
2026-12-02 12:33:54 UTC  CROP  P11 P11_c01.jpg scan_box=370,2852,553,2931 size=700x302
2026-12-02 12:33:54 UTC  CROP  P13 P13_c01.jpg scan_box=2031,2848,2196,2922 size=700x314
2026-12-02 12:35:29 UTC  READINGS  places=12 letters=24 seen_sha256=ebb0f6ec65e3e0a9e6430a534956b8507f5de8e47f7bcc4aee10989a5ec57c5a
2026-12-02 12:37:10 UTC  CROP  X01 X01_c01.jpg scan_box=316,919,1350,1044 size=700x85 on=page.jpg
2026-12-02 12:37:10 UTC  CROP  X02 X02_c01.jpg scan_box=888,1199,1096,1324 size=700x421 on=page.jpg
2026-12-02 12:37:10 UTC  CROP  P07 P07_c02.jpg scan_box=840,2404,1096,2480 size=700x208
2026-12-02 12:37:10 UTC  CROP  P05 P05_c02.jpg scan_box=1740,2015,2003,2143 size=700x341
2026-12-02 12:37:11 UTC  CROP  P03 P03_c02.jpg scan_box=294,1643,506,1725 size=700x271
2026-12-02 12:39:16 UTC  APPLY  places=12 changed=4 page_sha256=f3390b54aff54d1d5276bdfbace73158f3f004772647223da42e1ca9b4fc7abc answers_sha256=a65f74be89d3ea38e54206b8400474b44ba5b39524dee3d5685215c1856a7ee5 unknown_commands=0
2026-12-02 12:39:16 UTC  DONE  all conditions hold
2026-12-02 13:12:05 UTC  DONE  all conditions hold
```
