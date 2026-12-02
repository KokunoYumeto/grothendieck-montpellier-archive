# How the run worked: Q133_04_133_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_04_133_030

Page: cote 133, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:14:29 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=12
2026-12-02 13:15:56 UTC  CROP  P01 P01_c01.jpg scan_box=985,36,1119,111 size=700x392
2026-12-02 13:15:56 UTC  CROP  P03 P03_c01.jpg scan_box=737,164,1070,260 size=700x202
2026-12-02 13:15:56 UTC  CROP  P04 P04_c01.jpg scan_box=90,250,597,389 size=700x192
2026-12-02 13:15:57 UTC  CROP  P04 P04_c02.jpg scan_box=604,230,1130,383 size=700x204
2026-12-02 13:15:57 UTC  CROP  P05 P05_c01.jpg scan_box=96,369,211,498 size=624x700
2026-12-02 13:15:57 UTC  CROP  P05 P05_c02.jpg scan_box=95,511,200,661 size=490x700
2026-12-02 13:15:57 UTC  CROP  P06 P06_c01.jpg scan_box=184,798,647,921 size=700x186
2026-12-02 13:15:57 UTC  CROP  P07 P07_c01.jpg scan_box=442,900,783,1037 size=700x281
2026-12-02 13:15:58 UTC  CROP  P08 P08_c01.jpg scan_box=104,1102,602,1246 size=700x202
2026-12-02 13:15:58 UTC  CROP  P08 P08_c02.jpg scan_box=623,1097,1077,1265 size=700x259
2026-12-02 13:15:58 UTC  CROP  P09 P09_c01.jpg scan_box=99,1263,605,1354 size=700x126
2026-12-02 13:15:58 UTC  CROP  P09 P09_c02.jpg scan_box=768,1254,956,1345 size=700x339
2026-12-02 13:15:58 UTC  CROP  P10 P10_c01.jpg scan_box=768,1325,1112,1409 size=700x171
2026-12-02 13:15:58 UTC  CROP  P11 P11_c01.jpg scan_box=121,1348,700,1494 size=700x177
2026-12-02 13:15:59 UTC  CROP  P12 P12_c01.jpg scan_box=125,1470,710,1585 size=700x138
2026-12-02 13:17:36 UTC  CROP  P09 P09_c03.jpg scan_box=942,1250,1192,1348 size=700x274 on=G05
2026-12-02 13:18:07 UTC  READINGS  places=11 letters=22 seen_sha256=7a6678ff61eb817af534151c9ae5645d8943ea580cd4dc0631ce3946f11caded
2026-12-02 13:20:03 UTC  APPLY  places=11 changed=7 page_sha256=8c3e17d2abd2137570b14a952825231e5b71770a7c4f805c4c6595327dfb734a answers_sha256=46a42bfe00a24921b21fe8e5d4062385b88f015a84b53006bd7984bbdf1bad35 unknown_commands=0
2026-12-02 13:20:03 UTC  DONE  all conditions hold
2026-12-02 13:28:57 UTC  DONE  all conditions hold
```
