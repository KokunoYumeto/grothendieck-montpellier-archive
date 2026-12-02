# How the run worked: Q134x2_22_134-2_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_22_134-2_094

Page: cote 134-2, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 13:31:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X02 (none (G04 x1.00)).

## The log

```
2026-12-02 13:09:58 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=17
2026-12-02 13:11:01 UTC  CROP  P01 P01_c01.jpg scan_box=830,149,961,201 size=700x278
2026-12-02 13:11:02 UTC  CROP  P02 P02_c01.jpg scan_box=1443,215,1592,274 size=700x277
2026-12-02 13:11:02 UTC  CROP  P03 P03_c01.jpg scan_box=905,433,1011,483 size=700x330
2026-12-02 13:11:02 UTC  CROP  P04 P04_c01.jpg scan_box=756,489,898,540 size=700x251
2026-12-02 13:11:03 UTC  CROP  P05 P05_c01.jpg scan_box=682,589,790,647 size=700x376
2026-12-02 13:11:03 UTC  CROP  P07 P07_c01.jpg scan_box=696,762,827,821 size=700x315
2026-12-02 13:11:04 UTC  CROP  P08 P08_c01.jpg scan_box=1247,1019,1404,1079 size=700x268
2026-12-02 13:11:04 UTC  CROP  P11 P11_c01.jpg scan_box=972,1287,1114,1344 size=700x281
2026-12-02 13:11:05 UTC  CROP  P14 P14_c01.jpg scan_box=169,1610,314,1677 size=700x323
2026-12-02 13:11:05 UTC  CROP  P15 P15_c01.jpg scan_box=835,1613,961,1674 size=700x339
2026-12-02 13:11:06 UTC  CROP  P17 P17_c01.jpg scan_box=968,1881,1080,1933 size=700x325
2026-12-02 13:11:06 UTC  CROP  P19 P19_c01.jpg scan_box=15,47,92,128 size=665x700 on=page.jpg
2026-12-02 13:11:07 UTC  CROP  P20 P20_c01.jpg scan_box=51,1061,140,1241 size=346x700 on=page.jpg
2026-12-02 13:12:51 UTC  CROP  P08 P08_c02.jpg scan_box=1270,1032,1336,1078 size=700x488
2026-12-02 13:13:28 UTC  READINGS  places=13 letters=13 seen_sha256=fdd1cf82f5da7811cace59d63e06bf3c43618cb739d771d6a3bb0eb7b7014cc6
2026-12-02 13:15:36 UTC  CROP  P14 P14_c02.jpg scan_box=248,1510,569,1565 size=700x120
2026-12-02 13:15:36 UTC  CROP  X01 X01_c01.jpg scan_box=1177,587,1269,648 size=700x464 on=G02
2026-12-02 13:18:15 UTC  APPLY  places=13 changed=14 page_sha256=3e94f86819df9807bac108f12b7a184b07ff61dd7d4c53c4661b8f750f851af8 answers_sha256=f7f590a0dcb584af229a23f1658f373c5a56aa9fc43f1b750064fe327ec7450e unknown_commands=0
2026-12-02 13:18:15 UTC  DONE  all conditions hold
2026-12-02 13:31:05 UTC  DONE  all conditions hold
```
