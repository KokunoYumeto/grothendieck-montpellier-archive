# How the run worked: Q157x1_39_157-1_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_39_157-1_197

Page: cote 157-1, scan 197. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:06 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=22
2026-12-03 15:38:13 UTC  CROP  P02 P02_c01.jpg scan_box=590,277,693,364 size=700x591
2026-12-03 15:38:14 UTC  CROP  P05 P05_c01.jpg scan_box=1200,314,1421,402 size=700x279
2026-12-03 15:38:14 UTC  CROP  P06 P06_c01.jpg scan_box=1047,452,1521,531 size=700x117
2026-12-03 15:38:15 UTC  CROP  P08 P08_c01.jpg scan_box=235,682,400,783 size=700x428
2026-12-03 15:38:15 UTC  CROP  P08 P08_c02.jpg scan_box=1170,608,1271,700 size=700x638
2026-12-03 15:38:15 UTC  CROP  P11 P11_c01.jpg scan_box=1507,908,1634,984 size=700x419
2026-12-03 15:38:16 UTC  CROP  P13 P13_c01.jpg scan_box=342,1400,655,1498 size=700x219
2026-12-03 15:38:17 UTC  CROP  P14 P14_c01.jpg scan_box=497,1590,902,1700 size=700x190
2026-12-03 15:38:17 UTC  CROP  P15 P15_c01.jpg scan_box=1017,1621,1310,1724 size=700x246
2026-12-03 15:38:18 UTC  CROP  P16 P16_c01.jpg scan_box=1279,1520,1623,1630 size=700x224
2026-12-03 15:38:18 UTC  CROP  P19 P19_c01.jpg scan_box=1466,1715,1600,1818 size=700x538
2026-12-03 15:38:18 UTC  CROP  P21 P21_c01.jpg scan_box=258,2096,371,2199 size=700x638
2026-12-03 15:39:38 UTC  READINGS  places=11 letters=11 seen_sha256=69dc2f832f4eb14c303aa5cc1f102cf22e0aefc2a5ab0bb096b3e57d2a81432d
2026-12-03 15:41:49 UTC  APPLY  places=11 changed=8 page_sha256=86dbe7e846502e06c39a237448a093d6eb5cb13dc218ac170aeda59ec0fac26b answers_sha256=3422ee5e2ac0f9560b121b005f11a24b4bb0c3155a1e1383eb24c11596fb5cac unknown_commands=0
2026-12-03 15:41:49 UTC  DONE  all conditions hold
2026-12-03 16:05:06 UTC  DONE  all conditions hold
```
