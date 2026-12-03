# How the run worked: Q83_12_83_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_12_83_210

Page: cote 83, scan 210. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:32:32 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=25
2026-12-03 18:33:20 UTC  CROP  P01 P01_c01.jpg scan_box=870,153,947,216 size=700x573
2026-12-03 18:33:20 UTC  CROP  P03 P03_c01.jpg scan_box=1105,208,1162,262 size=700x663
2026-12-03 18:33:20 UTC  CROP  P06 P06_c01.jpg scan_box=1342,370,1482,418 size=700x240
2026-12-03 18:33:20 UTC  CROP  P10 P10_c01.jpg scan_box=1267,700,1539,751 size=700x131
2026-12-03 18:33:21 UTC  CROP  P11 P11_c01.jpg scan_box=810,756,972,803 size=700x203
2026-12-03 18:33:21 UTC  CROP  P14 P14_c01.jpg scan_box=1228,862,1308,913 size=700x446
2026-12-03 18:33:21 UTC  CROP  P16 P16_c01.jpg scan_box=1056,984,1123,1041 size=700x596
2026-12-03 18:33:21 UTC  CROP  P17 P17_c01.jpg scan_box=1405,1299,1460,1347 size=700x611
2026-12-03 18:33:21 UTC  CROP  P24 P24_c01.jpg scan_box=1297,1582,1444,1640 size=700x276
2026-12-03 18:33:21 UTC  CROP  P25 P25_c01.jpg scan_box=1537,1585,1617,1644 size=700x516
2026-12-03 18:34:25 UTC  READINGS  places=10 letters=10 seen_sha256=763414038ecaa70e14a2b4a8356287a0a47b5c78ecc3a4213a8407024b05b5c9
2026-12-03 18:34:25 UTC  CROP  P12 P12_c01.jpg scan_box=1142,737,1362,803 size=700x210
2026-12-03 18:35:21 UTC  CROP  P24 P24_c02.jpg scan_box=414,1517,496,1569 size=700x444
2026-12-03 18:36:39 UTC  APPLY  places=10 changed=8 page_sha256=61a7b7a08347898dc66a6ff18698cec9e4450ccadbf616ba52d749bd4dcf34f2 answers_sha256=64b211ea7c3b508e7ac38970b10289d78345002e399951439a773de951b67e29 unknown_commands=0
2026-12-03 18:36:39 UTC  DONE  all conditions hold
```
