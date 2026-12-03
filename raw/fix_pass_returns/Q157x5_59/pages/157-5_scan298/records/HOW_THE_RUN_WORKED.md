# How the run worked: Q157x5_59_157-5_298

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_59_157-5_298

Page: cote 157-5, scan 298. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:39:37 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=20
2026-12-03 18:40:15 UTC  CROP  P02 P02_c01.jpg scan_box=1071,83,1329,166 size=700x225
2026-12-03 18:40:16 UTC  CROP  P03 P03_c01.jpg scan_box=1060,276,1274,362 size=700x281
2026-12-03 18:40:16 UTC  CROP  P04 P04_c01.jpg scan_box=766,410,1155,508 size=700x176
2026-12-03 18:40:16 UTC  CROP  P07 P07_c01.jpg scan_box=1349,600,1605,696 size=700x262
2026-12-03 18:40:16 UTC  CROP  P11 P11_c01.jpg scan_box=836,829,1130,926 size=700x231
2026-12-03 18:40:16 UTC  CROP  P17 P17_c01.jpg scan_box=467,2007,727,2126 size=700x320
2026-12-03 18:40:16 UTC  CROP  P18 P18_c01.jpg scan_box=1045,1982,1206,2085 size=700x448
2026-12-03 18:40:17 UTC  CROP  P20 P20_c01.jpg scan_box=579,2199,960,2346 size=700x270
2026-12-03 18:40:59 UTC  CROP  P07 P07_c02.jpg scan_box=1362,606,1477,689 size=700x505
2026-12-03 18:40:59 UTC  CROP  P20 P20_c02.jpg scan_box=1101,2197,1234,2296 size=700x521
2026-12-03 18:41:14 UTC  READINGS  places=8 letters=8 seen_sha256=97da9ce5331d0c5c90277b95d4201bedf00017c158eb46041366f943008e75be
2026-12-03 18:42:44 UTC  CROP  X01 X01_c01.jpg scan_box=1200,508,1358,613 size=700x465 on=G02
2026-12-03 18:44:13 UTC  APPLY  places=8 changed=6 page_sha256=44c6cbe2025c5407eb05c63db9a0ce84c8334c1a6bc3a135914792e46179d6f9 answers_sha256=b3bcbb14f3e675d629d88de4482715dc5ab4621597db5c629abd84944d7634b2 unknown_commands=0
2026-12-03 18:44:13 UTC  DONE  all conditions hold
2026-12-03 18:49:19 UTC  DONE  all conditions hold
```
