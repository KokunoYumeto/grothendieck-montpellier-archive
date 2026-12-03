# How the run worked: Q157x3_57_157-3_286

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_57_157-3_286

Page: cote 157-3, scan 286. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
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
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:21 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=17
2026-12-03 20:43:33 UTC  CROP  P02 P02_c01.jpg scan_box=485,191,942,398 size=700x317
2026-12-03 20:43:33 UTC  CROP  P02 P02_c02.jpg scan_box=647,200,764,297 size=700x580
2026-12-03 20:43:33 UTC  CROP  P05 P05_c01.jpg scan_box=518,1095,636,1192 size=700x575
2026-12-03 20:43:33 UTC  CROP  P07 P07_c01.jpg scan_box=996,1324,1144,1435 size=700x525
2026-12-03 20:43:33 UTC  CROP  P12 P12_c01.jpg scan_box=950,1705,1660,1877 size=700x170
2026-12-03 20:43:33 UTC  CROP  P15 P15_c01.jpg scan_box=438,2034,573,2140 size=700x550
2026-12-03 20:43:33 UTC  CROP  P18 P18_c01.jpg scan_box=11,518,359,1049 size=459x700
2026-12-03 20:43:33 UTC  CROP  P11 P11_c01.jpg scan_box=495,1696,598,1779 size=700x564 on=G06
2026-12-03 20:43:53 UTC  READINGS  places=6 letters=6 seen_sha256=a59a9cdd4cabc9213b63e6fcb9191281ceab2b7b6ce740cf25a1ae7e85675cd5
2026-12-03 20:44:00 UTC  CROP  X01 X01_c01.jpg scan_box=371,1705,641,1782 size=700x200 on=G06
2026-12-03 20:44:00 UTC  CROP  X02 X02_c01.jpg scan_box=700,1184,977,1282 size=700x248 on=G05
2026-12-03 20:44:34 UTC  APPLY  places=6 changed=6 page_sha256=5da967b23cb6e996a6279b4a00c13f193d73575fc274866caeca3c37a92e1576 answers_sha256=f5cee9b0a8de06e90a51ef46b0b69537f435d176bf0c38bacc1bcfba8b12fce4 unknown_commands=0
2026-12-03 20:44:34 UTC  DONE  all conditions hold
2026-12-03 20:44:56 UTC  DONE  all conditions hold
2026-12-03 20:45:04 UTC  DONE  all conditions hold
```
