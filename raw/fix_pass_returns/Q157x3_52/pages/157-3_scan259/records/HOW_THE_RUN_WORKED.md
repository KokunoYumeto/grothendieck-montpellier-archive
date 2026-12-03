# How the run worked: Q157x3_52_157-3_259

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_52_157-3_259

Page: cote 157-3, scan 259. Written by tools/done.py from out/progress.log, 2026-12-03 18:29:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 2 |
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
2026-12-03 18:18:41 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-03 18:19:32 UTC  CROP  P02 P02_c01.jpg scan_box=939,77,1047,174 size=700x629
2026-12-03 18:19:32 UTC  CROP  P04 P04_c01.jpg scan_box=922,359,1033,437 size=700x492
2026-12-03 18:19:32 UTC  CROP  P05 P05_c01.jpg scan_box=1428,328,1655,423 size=700x293
2026-12-03 18:19:32 UTC  CROP  P06 P06_c01.jpg scan_box=540,470,667,559 size=700x491
2026-12-03 18:19:32 UTC  CROP  P08 P08_c01.jpg scan_box=673,682,945,773 size=700x234
2026-12-03 18:19:32 UTC  CROP  P09 P09_c01.jpg scan_box=886,753,1083,870 size=700x416
2026-12-03 18:19:32 UTC  CROP  P10 P10_c01.jpg scan_box=1078,842,1180,929 size=700x597
2026-12-03 18:19:33 UTC  CROP  P11 P11_c01.jpg scan_box=253,1015,438,1154 size=700x526
2026-12-03 18:19:33 UTC  CROP  P14 P14_c01.jpg scan_box=1393,1313,1516,1428 size=700x654
2026-12-03 18:19:33 UTC  CROP  P15 P15_c01.jpg scan_box=526,1579,929,1716 size=700x238
2026-12-03 18:19:33 UTC  CROP  P15 P15_c02.jpg scan_box=1224,1505,1640,1624 size=700x200
2026-12-03 18:19:33 UTC  CROP  P16 P16_c01.jpg scan_box=649,1869,815,1990 size=700x510
2026-12-03 18:20:45 UTC  READINGS  places=11 letters=11 seen_sha256=16fb705c8a575ca2a8f80ab95206613675a0b63af52dd0ac8709414872cf6b9e
2026-12-03 18:21:30 UTC  CROP  P10 P10_c02.jpg scan_box=239,728,330,808 size=700x615 on=G02
2026-12-03 18:22:16 UTC  APPLY  places=11 changed=8 page_sha256=37839550e02aa17c45a9e27e28023f82989999533eb687ba86a5dca62c353703 answers_sha256=35abd911b3f4e4ff98f7e8c77e8b5eb42c4bfa97e90b4cd6633f42a1e7361a38 unknown_commands=0
2026-12-03 18:22:16 UTC  DONE  all conditions hold
2026-12-03 18:29:20 UTC  DONE  all conditions hold
```
