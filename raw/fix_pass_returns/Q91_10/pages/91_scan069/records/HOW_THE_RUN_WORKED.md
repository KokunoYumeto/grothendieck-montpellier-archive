# How the run worked: Q91_10_91_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_10_91_069

Page: cote 91, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 12:50:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:28 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=12
2026-12-02 12:33:55 UTC  CROP  P02 P02_c01.jpg scan_box=321,180,396,232 size=700x485
2026-12-02 12:33:55 UTC  CROP  P03 P03_c01.jpg scan_box=1074,228,1337,321 size=700x248
2026-12-02 12:33:55 UTC  CROP  P07 P07_c01.jpg scan_box=641,613,910,706 size=700x242
2026-12-02 12:33:55 UTC  CROP  P07 P07_c02.jpg scan_box=1228,634,1408,721 size=700x338
2026-12-02 12:33:56 UTC  CROP  P07 P07_c03.jpg scan_box=1226,1015,1537,1101 size=700x194 on=G04
2026-12-02 12:33:56 UTC  CROP  P08 P08_c01.jpg scan_box=948,1263,1142,1340 size=700x278
2026-12-02 12:33:56 UTC  CROP  P08 P08_c02.jpg scan_box=1159,1283,1410,1358 size=700x209
2026-12-02 12:33:56 UTC  CROP  P11 P11_c01.jpg scan_box=939,1775,1286,1849 size=700x149 on=G06
2026-12-02 12:33:56 UTC  CROP  P12 P12_c01.jpg scan_box=986,2136,1424,2215 size=700x126
2026-12-02 12:33:57 UTC  CROP  P13 P13_c01.jpg scan_box=67,1832,480,2043 size=700x358
2026-12-02 12:33:57 UTC  CROP  P13 P13_c02.jpg scan_box=68,2013,433,2229 size=700x414
2026-12-02 12:35:49 UTC  READINGS  places=8 letters=15 seen_sha256=50fc1da84ec8a48b6a0b3a396295fba6aa2c6582fdfe639b245ba2583d2d8934
2026-12-02 12:37:43 UTC  CROP  X01 X01_c01.jpg scan_box=727,79,857,175 size=700x517 on=G01
2026-12-02 12:37:43 UTC  CROP  X02 X02_c01.jpg scan_box=483,490,659,565 size=700x298 on=G01
2026-12-02 12:37:43 UTC  CROP  X03 X03_c01.jpg scan_box=656,1524,983,1644 size=700x257 on=G05
2026-12-02 12:39:18 UTC  APPLY  places=8 changed=9 page_sha256=98e603fb40f96388d279c74563907cb3c58d093d8ec4c20c15e9a0c56359a7d7 answers_sha256=9b2e74e15fc12b8578e8d82bd65afa7f2963152154fb407e03c68b1faec96ca9 unknown_commands=0
2026-12-02 12:39:18 UTC  DONE  all conditions hold
2026-12-02 12:50:02 UTC  DONE  all conditions hold
```
