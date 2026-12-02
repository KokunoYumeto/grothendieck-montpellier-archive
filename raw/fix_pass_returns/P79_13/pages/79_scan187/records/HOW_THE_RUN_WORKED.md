# How the run worked: P79_13_79_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_13_79_187

Page: cote 79, scan 187. Written by tools/done.py from out/progress.log, 2026-12-02 08:27:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:41 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=23
2026-12-02 08:19:25 UTC  CROP  P01 P01_c01.jpg scan_box=655,52,934,184 size=700x331
2026-12-02 08:19:25 UTC  CROP  P02 P02_c01.jpg scan_box=542,260,780,356 size=700x282
2026-12-02 08:19:25 UTC  CROP  P02 P02_c02.jpg scan_box=828,241,1139,372 size=700x295
2026-12-02 08:19:26 UTC  CROP  P03 P03_c01.jpg scan_box=698,466,933,560 size=700x280
2026-12-02 08:19:26 UTC  CROP  P06 P06_c01.jpg scan_box=988,648,1114,740 size=700x511
2026-12-02 08:19:26 UTC  CROP  P07 P07_c01.jpg scan_box=712,758,1055,885 size=700x259
2026-12-02 08:19:26 UTC  CROP  P11 P11_c01.jpg scan_box=1356,1052,1552,1154 size=700x364
2026-12-02 08:19:26 UTC  CROP  P16 P16_c01.jpg scan_box=1315,1446,1584,1557 size=700x289
2026-12-02 08:19:26 UTC  CROP  P19 P19_c01.jpg scan_box=308,1786,402,1863 size=700x573
2026-12-02 08:19:27 UTC  CROP  P21 P21_c01.jpg scan_box=1425,1728,1526,1830 size=693x700
2026-12-02 08:19:27 UTC  CROP  P23 P23_c01.jpg scan_box=572,2163,744,2258 size=700x387
2026-12-02 08:19:27 UTC  CROP  P23 P23_c02.jpg scan_box=872,2113,1035,2229 size=700x498
2026-12-02 08:19:27 UTC  CROP  P23 P23_c03.jpg scan_box=1230,2054,1660,2199 size=700x236
2026-12-02 08:19:27 UTC  CROP  P24 P24_c01.jpg scan_box=32,71,337,305 size=700x537
2026-12-02 08:19:27 UTC  CROP  P25 P25_c01.jpg scan_box=23,272,431,557 size=700x489
2026-12-02 08:19:27 UTC  CROP  P25 P25_c02.jpg scan_box=16,518,473,812 size=700x450
2026-12-02 08:19:28 UTC  CROP  P25 P25_c03.jpg scan_box=12,793,366,1197 size=613x700
2026-12-02 08:19:28 UTC  CROP  P22 P22_c01.jpg scan_box=752,1906,928,2025 size=700x473
2026-12-02 08:22:46 UTC  READINGS  places=14 letters=28 seen_sha256=5a6059988a4ebe113bfd8a86c67d175ff5e38b15b692defe157e4efcef04a9dd
2026-12-02 08:27:50 UTC  APPLY  places=14 changed=7 page_sha256=3279797254183b176022c36b5ae5f677146546983dbd433e42857b5779a48e91 answers_sha256=87f1ef824aa5c764255670eeba5c6e78e5d35d5a70ceec5d0c9247dd2caeb5b7 unknown_commands=0
2026-12-02 08:27:50 UTC  DONE  all conditions hold
```
