# How the run worked: Q158_09_158_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_09_158_053

Page: cote 158, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:29 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=22
2026-12-02 09:37:03 UTC  CROP  P02 P02_c01.jpg scan_box=1177,317,1517,442 size=700x257
2026-12-02 09:37:03 UTC  CROP  P04 P04_c01.jpg scan_box=906,387,1049,496 size=700x534
2026-12-02 09:37:03 UTC  CROP  P05 P05_c01.jpg scan_box=1290,423,1525,505 size=700x244
2026-12-02 09:37:04 UTC  CROP  P06 P06_c01.jpg scan_box=828,483,1183,611 size=700x252
2026-12-02 09:37:04 UTC  CROP  P07 P07_c01.jpg scan_box=256,709,392,823 size=700x587
2026-12-02 09:37:04 UTC  CROP  P09 P09_c01.jpg scan_box=1373,638,1666,745 size=700x256
2026-12-02 09:37:04 UTC  CROP  P12 P12_c01.jpg scan_box=1355,1093,1510,1197 size=700x470
2026-12-02 09:37:04 UTC  CROP  P13 P13_c01.jpg scan_box=1326,1222,1649,1367 size=700x314
2026-12-02 09:37:05 UTC  CROP  P14 P14_c01.jpg scan_box=1032,1371,1337,1474 size=700x236
2026-12-02 09:37:05 UTC  CROP  P15 P15_c01.jpg scan_box=1336,1446,1527,1579 size=700x487
2026-12-02 09:37:05 UTC  CROP  P16 P16_c01.jpg scan_box=243,1579,771,1805 size=700x300
2026-12-02 09:37:05 UTC  CROP  P18 P18_c01.jpg scan_box=587,2020,727,2127 size=700x535
2026-12-02 09:37:06 UTC  CROP  P19 P19_c01.jpg scan_box=220,2160,337,2241 size=700x485
2026-12-02 09:37:06 UTC  CROP  P21 P21_c01.jpg scan_box=370,2277,545,2359 size=700x328
2026-12-02 09:38:16 UTC  READINGS  places=14 letters=28 seen_sha256=087367952fc63ef2b19fd1689917d2dfd2a5d8bd11f688a490bc979e1c364836
2026-12-02 09:40:37 UTC  CROP  P20 P20_c01.jpg scan_box=360,2198,733,2321 size=700x231 on=G03
2026-12-02 09:40:37 UTC  CROP  P22 P22_c01.jpg scan_box=829,2263,1475,2351 size=700x95 on=page.jpg
2026-12-02 09:42:40 UTC  APPLY  places=14 changed=4 page_sha256=1bbe9ba10f946b8e94698d536b707bbcc98583f391c5ddf9b316ba2e1aa204e8 answers_sha256=f5c7b80ec3efa7afa65d29a6625fed6fd2f941049f5355f21f7e9f4574949188 unknown_commands=0
2026-12-02 09:42:40 UTC  DONE  all conditions hold
2026-12-02 09:53:03 UTC  DONE  all conditions hold
```
