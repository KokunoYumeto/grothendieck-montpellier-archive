# How the run worked: Q23_08_23_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_08_23_064

Page: cote 23, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 11:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:46 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=38
2026-12-02 11:40:42 UTC  CROP  P03 P03_c01.jpg scan_box=1266,125,1331,176 size=700x549
2026-12-02 11:40:42 UTC  CROP  P04 P04_c01.jpg scan_box=889,273,1132,355 size=700x236
2026-12-02 11:40:42 UTC  CROP  P04 P04_c02.jpg scan_box=624,530,755,574 size=700x235
2026-12-02 11:40:42 UTC  CROP  P08 P08_c01.jpg scan_box=284,866,401,918 size=700x311
2026-12-02 11:40:42 UTC  CROP  P17 P17_c01.jpg scan_box=586,1336,735,1385 size=700x230
2026-12-02 11:40:42 UTC  CROP  P25 P25_c01.jpg scan_box=1276,1516,1691,1581 size=700x110
2026-12-02 11:40:43 UTC  CROP  P26 P26_c01.jpg scan_box=63,1584,138,1660 size=691x700
2026-12-02 11:40:43 UTC  CROP  P28 P28_c01.jpg scan_box=62,1742,135,1813 size=700x681
2026-12-02 11:40:43 UTC  CROP  P39 P39_c01.jpg scan_box=62,1581,252,1657 size=700x280 on=G06
2026-12-02 11:40:43 UTC  CROP  P40 P40_c01.jpg scan_box=62,1736,236,1820 size=700x338 on=G06
2026-12-02 11:40:43 UTC  CROP  P06 P06_c01.jpg scan_box=777,742,911,806 size=700x334
2026-12-02 11:41:26 UTC  READINGS  places=9 letters=18 seen_sha256=0464eadc4f604f0dd86995e101dcc126d7915a59b6a0a33b57f4afdac849d391
2026-12-02 11:42:06 UTC  CROP  P11 P11_c01.jpg scan_box=1195,1208,1333,1272 size=700x325
2026-12-02 11:43:21 UTC  APPLY  places=9 changed=2 page_sha256=4b3b9af54237b3eb58a9466f8ccb754208b9600435aa486ec08b8e2cf7ef110b answers_sha256=a98f2c08b2f577c37d5a4b63d9838bffcecc0e449e113359cbfef2bfdcbcd432 unknown_commands=0
2026-12-02 11:43:22 UTC  DONE  all conditions hold
2026-12-02 11:52:34 UTC  DONE  all conditions hold
```
