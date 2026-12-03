# How the run worked: Q156x9_10_156-9_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_10_156-9_047

Page: cote 156-9, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 14:52:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X01 (none (G04 x0.72)).

## The log

```
2026-12-03 14:45:23 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=13
2026-12-03 14:46:14 UTC  CROP  P01 P01_c01.jpg scan_box=1125,194,1312,292 size=700x367
2026-12-03 14:46:14 UTC  CROP  P02 P02_c01.jpg scan_box=869,359,1198,461 size=700x217
2026-12-03 14:46:14 UTC  CROP  P03 P03_c01.jpg scan_box=1277,363,1358,430 size=700x579
2026-12-03 14:46:14 UTC  CROP  P04 P04_c01.jpg scan_box=857,572,1243,677 size=700x190
2026-12-03 14:46:14 UTC  CROP  P05 P05_c01.jpg scan_box=287,779,1044,904 size=700x116
2026-12-03 14:46:15 UTC  CROP  P06 P06_c01.jpg scan_box=1463,851,1669,970 size=700x404
2026-12-03 14:46:15 UTC  CROP  P07 P07_c01.jpg scan_box=588,1205,718,1301 size=700x517
2026-12-03 14:46:15 UTC  CROP  P08 P08_c01.jpg scan_box=270,1341,421,1422 size=700x375
2026-12-03 14:46:15 UTC  CROP  P09 P09_c01.jpg scan_box=1216,1654,1569,1773 size=700x236
2026-12-03 14:46:15 UTC  CROP  P10 P10_c01.jpg scan_box=1433,1841,1513,1959 size=475x700
2026-12-03 14:46:15 UTC  CROP  P11 P11_c01.jpg scan_box=1216,2033,1547,2199 size=700x351
2026-12-03 14:46:16 UTC  CROP  P12 P12_c01.jpg scan_box=157,2175,606,2256 size=700x126
2026-12-03 14:46:16 UTC  CROP  P13 P13_c01.jpg scan_box=1076,2168,1364,2286 size=700x287
2026-12-03 14:46:16 UTC  CROP  P14 P14_c01.jpg scan_box=25,1618,658,2076 size=700x506 on=G04
2026-12-03 14:47:53 UTC  READINGS  places=13 letters=24 seen_sha256=44d8c9447596726c288496b4b93368513604799d448e61be60ee25ea9d3efb52
2026-12-03 14:49:11 UTC  CROP  P11 P11_c02.jpg scan_box=526,2119,908,2202 size=700x152
2026-12-03 14:52:00 UTC  APPLY  places=13 changed=10 page_sha256=b9d6b83fdbfb59ca2deeff9051bc65a663a2dc6fafdeff640c8fa890322b82ee answers_sha256=cb85c949ae13baed82f23836676b5118781422c3e14266e85426632737da3ba2 unknown_commands=0
2026-12-03 14:52:00 UTC  DONE  all conditions hold
```
