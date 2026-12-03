# How the run worked: Q157x5a_18_157-5_615

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_18_157-5_615

Page: cote 157-5, scan 615. Written by tools/done.py from out/progress.log, 2026-12-03 16:59:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:55:40 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=13
2026-12-03 16:56:12 UTC  CROP  P01 P01_c01.jpg scan_box=518,130,846,229 size=700x211
2026-12-03 16:56:13 UTC  CROP  P04 P04_c01.jpg scan_box=343,296,661,419 size=700x271
2026-12-03 16:56:13 UTC  CROP  P07 P07_c01.jpg scan_box=925,727,1154,829 size=700x312
2026-12-03 16:56:13 UTC  CROP  P08 P08_c01.jpg scan_box=1376,1301,1650,1417 size=700x296
2026-12-03 16:56:14 UTC  CROP  P09 P09_c01.jpg scan_box=493,1623,760,1725 size=700x267
2026-12-03 16:56:14 UTC  CROP  P10 P10_c01.jpg scan_box=203,2096,309,2175 size=700x522
2026-12-03 16:56:59 UTC  READINGS  places=6 letters=6 seen_sha256=33efae39d9c015f5809a64464b5f58ea9207c92ad7fb29c9cc343a738f621e75
2026-12-03 16:57:56 UTC  CROP  X01 X01_c01.jpg scan_box=1292,352,1470,438 size=700x338 on=G01
2026-12-03 16:57:56 UTC  CROP  X02 X02_c01.jpg scan_box=857,2233,1069,2299 size=700x218 on=G05
2026-12-03 16:59:35 UTC  APPLY  places=6 changed=4 page_sha256=7ed0216d4a4fd47b86c2a356a76bb90c13507b74e9fe77f7f0f8eba04959dee3 answers_sha256=3ad0c38a9194b18aa27dbc8fb009461281c0e4b87b7ab6a4feb64fa34c041061 unknown_commands=0
2026-12-03 16:59:35 UTC  DONE  all conditions hold
```
