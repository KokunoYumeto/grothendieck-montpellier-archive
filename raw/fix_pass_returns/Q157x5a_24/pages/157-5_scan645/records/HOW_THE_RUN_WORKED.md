# How the run worked: Q157x5a_24_157-5_645

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_24_157-5_645

Page: cote 157-5, scan 645. Written by tools/done.py from out/progress.log, 2026-12-03 17:04:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X01 (none (G02 x0.77)).

## The log

```
2026-12-03 16:58:29 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=21
2026-12-03 16:59:11 UTC  CROP  P03 P03_c01.jpg scan_box=1453,435,1668,538 size=700x335
2026-12-03 16:59:12 UTC  CROP  P05 P05_c01.jpg scan_box=1125,570,1399,672 size=700x261
2026-12-03 16:59:12 UTC  CROP  P08 P08_c01.jpg scan_box=995,803,1119,875 size=700x406
2026-12-03 16:59:12 UTC  CROP  P09 P09_c01.jpg scan_box=202,1141,705,1234 size=700x129
2026-12-03 16:59:12 UTC  CROP  P11 P11_c01.jpg scan_box=536,1205,1059,1304 size=700x133
2026-12-03 16:59:12 UTC  CROP  P11 P11_c02.jpg scan_box=1029,1187,1552,1280 size=700x124
2026-12-03 16:59:13 UTC  CROP  P12 P12_c01.jpg scan_box=1333,1324,1543,1403 size=700x263
2026-12-03 16:59:13 UTC  CROP  P16 P16_c01.jpg scan_box=348,1638,713,1775 size=700x263
2026-12-03 16:59:13 UTC  CROP  P17 P17_c01.jpg scan_box=935,1722,1217,1818 size=700x238
2026-12-03 16:59:13 UTC  CROP  P21 P21_c01.jpg scan_box=780,2135,911,2247 size=700x598
2026-12-03 16:59:13 UTC  CROP  P21 P21_c02.jpg scan_box=1068,2112,1277,2232 size=700x402
2026-12-03 17:00:14 UTC  CROP  P09 P09_c02.jpg scan_box=549,1137,671,1233 size=700x551
2026-12-03 17:01:22 UTC  READINGS  places=9 letters=9 seen_sha256=5331917debb6369e388e46d249f75bbdea9acd179115067849913c5842dfac83
2026-12-03 17:04:23 UTC  APPLY  places=9 changed=9 page_sha256=78d8363c8d5782b23bd57e560c7650e9fab92babf67f9a894f49f19d28325b8c answers_sha256=a73342e2c887167a967ce61d0760910028ac2cbff4464d09ea97ea9cc0aff2a0 unknown_commands=0
2026-12-03 17:04:23 UTC  DONE  all conditions hold
```
