# How the run worked: Q23_01_23_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_01_23_021

Page: cote 23, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:31 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=31
2026-12-02 12:42:39 UTC  CROP  P01 P01_c01.jpg scan_box=323,86,674,177 size=700x181
2026-12-02 12:42:39 UTC  CROP  P03 P03_c01.jpg scan_box=340,173,757,283 size=700x185
2026-12-02 12:42:39 UTC  CROP  P07 P07_c01.jpg scan_box=360,402,516,515 size=700x507
2026-12-02 12:42:39 UTC  CROP  P07 P07_c02.jpg scan_box=511,401,708,514 size=700x402
2026-12-02 12:42:40 UTC  CROP  P09 P09_c01.jpg scan_box=1008,519,1340,634 size=700x242
2026-12-02 12:42:40 UTC  CROP  P12 P12_c01.jpg scan_box=791,745,1267,855 size=700x162
2026-12-02 12:42:40 UTC  CROP  P13 P13_c01.jpg scan_box=1312,836,1409,926 size=700x649
2026-12-02 12:42:40 UTC  CROP  P16 P16_c01.jpg scan_box=622,1204,1000,1329 size=700x231
2026-12-02 12:42:40 UTC  CROP  P16 P16_c02.jpg scan_box=1113,1211,1399,1319 size=700x264
2026-12-02 12:42:41 UTC  CROP  P18 P18_c01.jpg scan_box=409,1541,899,1650 size=700x156
2026-12-02 12:42:41 UTC  CROP  P19 P19_c01.jpg scan_box=1221,1578,1392,1659 size=700x332
2026-12-02 12:42:41 UTC  CROP  P21 P21_c01.jpg scan_box=926,1659,1116,1740 size=700x298
2026-12-02 12:42:41 UTC  CROP  P25 P25_c01.jpg scan_box=991,1865,1257,1969 size=700x274
2026-12-02 12:42:41 UTC  CROP  P26 P26_c01.jpg scan_box=415,1962,712,2071 size=700x257
2026-12-02 12:42:42 UTC  CROP  P28 P28_c01.jpg scan_box=1393,1891,1657,2016 size=700x331
2026-12-02 12:42:42 UTC  CROP  P31 P31_c01.jpg scan_box=416,2081,1001,2162 size=700x97 on=page.jpg
2026-12-02 12:42:42 UTC  CROP  P31 P31_c02.jpg scan_box=981,2085,1654,2162 size=700x80 on=page.jpg
2026-12-02 12:42:42 UTC  CROP  P32 P32_c01.jpg scan_box=15,1790,420,2162 size=700x643
2026-12-02 12:45:15 UTC  READINGS  places=15 letters=30 seen_sha256=814e3f286e7289aa8d96ebbb0f6e14430944cc63e45355a3138189b850fde36f
2026-12-02 12:46:05 UTC  CROP  P32 P32_c02.jpg scan_box=68,1951,401,2135 size=700x387
2026-12-02 12:47:55 UTC  CROP  X01 X01_c01.jpg scan_box=541,2074,700,2139 size=700x286 on=G04
2026-12-02 12:49:35 UTC  APPLY  places=15 changed=4 page_sha256=6462867540dada298461f5fda75302d05f2ed510b18e10f1012787e434e9e793 answers_sha256=09ddb6ff4b11dea14590322fa4a25e0f01f2e8f65425715fd8b46278d36ad756 unknown_commands=0
2026-12-02 12:49:35 UTC  DONE  all conditions hold
2026-12-02 13:00:21 UTC  DONE  all conditions hold
```
