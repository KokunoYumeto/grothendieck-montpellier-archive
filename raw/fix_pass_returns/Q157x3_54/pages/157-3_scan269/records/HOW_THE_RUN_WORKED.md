# How the run worked: Q157x3_54_157-3_269

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_54_157-3_269

Page: cote 157-3, scan 269. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:09 UTC.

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
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:05:18 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-03 16:06:07 UTC  CROP  P02 P02_c01.jpg scan_box=629,691,875,792 size=700x287
2026-12-03 16:06:08 UTC  CROP  P02 P02_c02.jpg scan_box=959,655,1502,761 size=700x137
2026-12-03 16:06:08 UTC  CROP  P06 P06_c01.jpg scan_box=1618,984,1667,1052 size=504x700
2026-12-03 16:06:08 UTC  CROP  P07 P07_c01.jpg scan_box=529,1123,747,1209 size=700x276
2026-12-03 16:06:08 UTC  CROP  P08 P08_c01.jpg scan_box=763,1099,945,1195 size=700x369
2026-12-03 16:06:09 UTC  CROP  P10 P10_c01.jpg scan_box=1056,1731,1354,1797 size=700x155
2026-12-03 16:06:09 UTC  CROP  P11 P11_c01.jpg scan_box=396,2092,475,2168 size=700x673
2026-12-03 16:06:09 UTC  CROP  P12 P12_c01.jpg scan_box=685,2156,768,2227 size=700x599
2026-12-03 16:07:19 UTC  READINGS  places=7 letters=7 seen_sha256=9dedbf5fd5a80f5971e0db8f18a832800f18deffcbe2b439c78efff5241bf30a
2026-12-03 16:08:55 UTC  APPLY  places=7 changed=7 page_sha256=4db032172bb0648b018c3bcc3e990c33f8f9f09269e1fb8845afc9752c3c8ac6 answers_sha256=f748c498f001e7697943e46387dcaae0abb588f6089031025e4a7f3e2805b9e2 unknown_commands=0
2026-12-03 16:08:55 UTC  DONE  all conditions hold
2026-12-03 16:24:09 UTC  DONE  all conditions hold
```
