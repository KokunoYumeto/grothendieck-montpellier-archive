# How the run worked: Q88_01_88_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_01_88_006

Page: cote 88, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:59 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-02 11:44:40 UTC  CROP  P01 P01_c01.jpg scan_box=1499,206,1647,297 size=700x430
2026-12-02 11:44:40 UTC  CROP  P02 P02_c01.jpg scan_box=254,419,561,520 size=700x230
2026-12-02 11:44:40 UTC  CROP  P03 P03_c01.jpg scan_box=1171,359,1590,503 size=700x241
2026-12-02 11:44:40 UTC  CROP  P05 P05_c01.jpg scan_box=222,639,498,757 size=700x299
2026-12-02 11:44:40 UTC  CROP  P06 P06_c01.jpg scan_box=923,788,1023,852 size=700x448
2026-12-02 11:44:41 UTC  CROP  P08 P08_c01.jpg scan_box=254,1185,551,1284 size=700x233
2026-12-02 11:44:41 UTC  CROP  P09 P09_c01.jpg scan_box=1163,1172,1341,1235 size=700x248
2026-12-02 11:44:41 UTC  CROP  P10 P10_c01.jpg scan_box=926,1231,1224,1317 size=700x202
2026-12-02 11:44:41 UTC  CROP  P11 P11_c01.jpg scan_box=255,1406,668,1499 size=700x158
2026-12-02 11:44:41 UTC  CROP  P12 P12_c01.jpg scan_box=883,1404,1062,1490 size=700x336
2026-12-02 11:44:42 UTC  CROP  P13 P13_c01.jpg scan_box=1138,1843,1297,1931 size=700x387
2026-12-02 11:44:42 UTC  CROP  P14 P14_c01.jpg scan_box=1318,2013,1564,2125 size=700x319
2026-12-02 11:44:42 UTC  CROP  P15 P15_c01.jpg scan_box=595,2159,792,2247 size=700x313
2026-12-02 11:44:42 UTC  CROP  P15 P15_c02.jpg scan_box=827,2152,998,2233 size=700x332
2026-12-02 11:44:42 UTC  CROP  P16 P16_c01.jpg scan_box=1126,2169,1213,2239 size=700x563
2026-12-02 11:44:43 UTC  CROP  P17 P17_c01.jpg scan_box=1370,2259,1483,2327 size=700x421
2026-12-02 11:44:43 UTC  CROP  P18 P18_c01.jpg scan_box=1494,2260,1552,2327 size=606x700
2026-12-02 11:44:43 UTC  CROP  P11 P11_c02.jpg scan_box=223,1498,901,1762 size=700x273 on=page.jpg
2026-12-02 11:44:43 UTC  CROP  P12 P12_c02.jpg scan_box=901,1498,1631,1762 size=700x253 on=page.jpg
2026-12-02 11:45:55 UTC  READINGS  places=16 letters=31 seen_sha256=1df75596de6e92c9d3b95ed7b9d5ac4ec8c4de439c27935b1caa4162017bae15
2026-12-02 11:48:29 UTC  APPLY  places=16 changed=4 page_sha256=fd2b1b6e2ea7177f51c336a2e17f2eaaccdd35ca9f557d138c5f314bc4a71c48 answers_sha256=ef91880e961d34fd4b7e4a536df1cf2d45f19dd0d440db9ee1a9352ec9794016 unknown_commands=0
2026-12-02 11:48:29 UTC  DONE  all conditions hold
2026-12-02 12:00:52 UTC  DONE  all conditions hold
```
