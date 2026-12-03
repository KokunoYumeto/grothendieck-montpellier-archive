# How the run worked: Q157x1_06_157-1_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_06_157-1_028

Page: cote 157-1, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 18:20:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:14:53 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=19
2026-12-03 18:16:05 UTC  CROP  P03 P03_c01.jpg scan_box=849,600,1025,675 size=700x298
2026-12-03 18:16:05 UTC  CROP  P04 P04_c01.jpg scan_box=582,696,685,758 size=700x421
2026-12-03 18:16:06 UTC  CROP  P05 P05_c01.jpg scan_box=684,688,778,746 size=700x432
2026-12-03 18:16:06 UTC  CROP  P07 P07_c01.jpg scan_box=689,849,815,931 size=700x456
2026-12-03 18:16:07 UTC  CROP  P08 P08_c01.jpg scan_box=1105,826,1429,894 size=700x147
2026-12-03 18:16:07 UTC  CROP  P09 P09_c01.jpg scan_box=1040,921,1226,990 size=700x260
2026-12-03 18:16:07 UTC  CROP  P10 P10_c01.jpg scan_box=652,1026,1005,1103 size=700x153
2026-12-03 18:16:08 UTC  CROP  P15 P15_c01.jpg scan_box=419,1379,567,1459 size=700x378
2026-12-03 18:16:08 UTC  CROP  P18 P18_c01.jpg scan_box=651,2037,765,2107 size=700x430
2026-12-03 18:16:09 UTC  CROP  P18 P18_c02.jpg scan_box=1004,2021,1172,2088 size=700x279
2026-12-03 18:16:09 UTC  CROP  P18 P18_c03.jpg scan_box=1177,1994,1287,2111 size=658x700
2026-12-03 18:16:10 UTC  CROP  P02 P02_c01.jpg scan_box=712,416,994,506 size=700x223
2026-12-03 18:16:10 UTC  CROP  P11 P11_c01.jpg scan_box=218,1120,750,1205 size=700x112
2026-12-03 18:17:10 UTC  READINGS  places=9 letters=9 seen_sha256=645a402243907948b82aafaa5f6d3d70a1da2bef6c9298ba0a5fe9f1b3ca77ab
2026-12-03 18:19:28 UTC  CROP  P19 P19_c01.jpg scan_box=1534,2182,1663,2254 size=700x391
2026-12-03 18:19:28 UTC  CROP  X01 X01_c01.jpg scan_box=534,1487,737,1550 size=700x217 on=G05
2026-12-03 18:20:26 UTC  APPLY  places=9 changed=7 page_sha256=8f374885b207425645f093fbd0db91cab55be09127a1924e4ddee56aa1db6ed1 answers_sha256=38e005496156a45c50852877599c2776de2fe2189a375d30f769ab0205a01d3a unknown_commands=0
2026-12-03 18:20:27 UTC  DONE  all conditions hold
```
