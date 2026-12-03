# How the run worked: Q64_23_64_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_23_64_071

Page: cote 64, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:54 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=16
2026-12-03 15:21:00 UTC  CROP  P01 P01_c01.jpg scan_box=1284,11,1676,92 size=700x145 on=page.jpg
2026-12-03 15:21:00 UTC  CROP  P02 P02_c01.jpg scan_box=843,53,1035,124 size=700x259
2026-12-03 15:21:00 UTC  CROP  P03 P03_c01.jpg scan_box=1245,67,1588,143 size=700x155 on=page.jpg
2026-12-03 15:21:01 UTC  CROP  P06 P06_c01.jpg scan_box=1348,579,1436,676 size=635x700
2026-12-03 15:21:01 UTC  CROP  P11 P11_c01.jpg scan_box=250,1339,411,1427 size=700x383
2026-12-03 15:21:01 UTC  CROP  P13 P13_c01.jpg scan_box=1471,1244,1609,1345 size=700x512
2026-12-03 15:21:02 UTC  CROP  P16 P16_c01.jpg scan_box=512,2151,813,2271 size=700x279
2026-12-03 15:21:02 UTC  CROP  P16 P16_c02.jpg scan_box=815,2127,953,2217 size=700x457
2026-12-03 15:22:22 UTC  READINGS  places=7 letters=14 seen_sha256=1f8add89c7f96e4d743ddafc771ebe32f61b4c9dbee961f36da03998270263eb
2026-12-03 15:25:22 UTC  APPLY  places=7 changed=4 page_sha256=ea30146ec40c5290d5f52cfe9c2b29f5e6c968833b80792f7c944e385fac5f4f answers_sha256=5a86bcc0cef11e1ce22569e211ddae203bb0c2fafb9f2c7991ee42e1f9290a64 unknown_commands=0
2026-12-03 15:25:22 UTC  DONE  all conditions hold
```
