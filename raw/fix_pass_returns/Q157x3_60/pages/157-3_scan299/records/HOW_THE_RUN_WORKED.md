# How the run worked: Q157x3_60_157-3_299

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_60_157-3_299

Page: cote 157-3, scan 299. Written by tools/done.py from out/progress.log, 2026-12-03 17:11:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:08:45 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=18
2026-12-03 17:09:29 UTC  CROP  P02 P02_c01.jpg scan_box=650,344,842,389 size=700x164
2026-12-03 17:09:29 UTC  CROP  P07 P07_c01.jpg scan_box=1550,781,1630,850 size=700x604
2026-12-03 17:09:29 UTC  CROP  P11 P11_c01.jpg scan_box=405,1689,654,1776 size=700x245
2026-12-03 17:09:29 UTC  CROP  P14 P14_c01.jpg scan_box=290,1792,624,1867 size=700x157
2026-12-03 17:09:30 UTC  CROP  P17 P17_c01.jpg scan_box=1008,2212,1207,2320 size=700x380
2026-12-03 17:09:30 UTC  CROP  X01 X01_c01.jpg scan_box=920,1849,1066,1987 size=700x662 on=G05
2026-12-03 17:09:30 UTC  CROP  P16 P16_c01.jpg scan_box=879,2100,1171,2199 size=700x237 on=G05
2026-12-03 17:10:15 UTC  READINGS  places=5 letters=5 seen_sha256=fc24b3319b1c2414391ff4af0a08d2f6f58ffd78e3b4ee3379e6aae6f2c3a5ca
2026-12-03 17:11:53 UTC  APPLY  places=5 changed=4 page_sha256=0fab69bba6724e09ec560cf3413ca2fefd4e28d2193a6e515804485beb1aae94 answers_sha256=19055febf195fa0156bcf1fe7472e81dbd080f09f65337d0899095183836138a unknown_commands=0
2026-12-03 17:11:53 UTC  DONE  all conditions hold
```
