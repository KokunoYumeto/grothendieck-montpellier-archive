# How the run worked: Q157x4_61_157-4_307

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_61_157-4_307

Page: cote 157-4, scan 307. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:34:49 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=19
2026-12-03 18:35:21 UTC  CROP  P04 P04_c01.jpg scan_box=524,412,632,478 size=700x428
2026-12-03 18:35:21 UTC  CROP  P06 P06_c01.jpg scan_box=1376,662,1546,743 size=700x334
2026-12-03 18:35:21 UTC  CROP  P10 P10_c01.jpg scan_box=1248,1016,1507,1116 size=700x270
2026-12-03 18:35:21 UTC  CROP  P13 P13_c01.jpg scan_box=1181,1383,1492,1474 size=700x205
2026-12-03 18:35:21 UTC  CROP  P15 P15_c01.jpg scan_box=273,1645,562,1755 size=700x266
2026-12-03 18:35:55 UTC  READINGS  places=5 letters=5 seen_sha256=bbd8995157283c731b320532c358d41b0a91b23d154d333b4aedb37409b31024
2026-12-03 18:36:29 UTC  CROP  X01 X01_c01.jpg scan_box=925,1611,1020,1692 size=700x597 on=G03
2026-12-03 18:36:30 UTC  CROP  P10 P10_c02.jpg scan_box=406,415,500,504 size=700x663 on=G01
2026-12-03 18:37:19 UTC  APPLY  places=5 changed=4 page_sha256=fbad2c201b4b1dee37ae3b63f03392999f88ed938886822e6927d54ea237efc0 answers_sha256=c28536d8aba1c9502ba2bafcb249440c64b4912071e5584fb2e4195785fb8f4b unknown_commands=0
2026-12-03 18:37:19 UTC  DONE  all conditions hold
2026-12-03 18:42:24 UTC  DONE  all conditions hold
```
