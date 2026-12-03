# How the run worked: Q25_29_25_141

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_29_25_141

Page: cote 25, scan 141. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:31 UTC.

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
| mine | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:29:19 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=21
2026-12-03 14:30:39 UTC  CROP  P04 P04_c01.jpg scan_box=688,621,1301,676 size=700x63
2026-12-03 14:30:39 UTC  CROP  P13 P13_c01.jpg scan_box=752,1132,885,1186 size=700x284
2026-12-03 14:30:40 UTC  CROP  P16 P16_c01.jpg scan_box=401,1794,498,1849 size=700x397
2026-12-03 14:30:40 UTC  CROP  P17 P17_c01.jpg scan_box=1010,1788,1294,1849 size=700x150
2026-12-03 14:30:40 UTC  CROP  P18 P18_c01.jpg scan_box=582,1939,757,1994 size=700x220
2026-12-03 14:30:40 UTC  CROP  P20 P20_c01.jpg scan_box=203,2005,300,2061 size=700x404
2026-12-03 14:30:40 UTC  CROP  X01 X01_c01.jpg scan_box=410,237,464,279 size=700x544 on=G01
2026-12-03 14:30:40 UTC  CROP  X02 X02_c01.jpg scan_box=392,394,447,440 size=700x585 on=G02
2026-12-03 14:31:24 UTC  READINGS  places=6 letters=6 seen_sha256=37129a80fa9345b444698608f1522e5af4d1d7e83c7773b12f285fa0bcf31964
2026-12-03 14:31:33 UTC  CROP  X03 X03_c01.jpg scan_box=1094,1550,1219,1629 size=700x442 on=G05
2026-12-03 14:32:48 UTC  CROP  X04 X04_c01.jpg scan_box=203,1929,274,1985 size=700x552 on=G06
2026-12-03 14:33:37 UTC  APPLY  places=6 changed=8 page_sha256=d1c486a5fe3158cc6c285f02c5d4d820287b4bc54ece92cdf53fca9a08f65382 answers_sha256=53332e5e41a5cee234bacdb9e14688693ac824edfe554d674ad34e63535d708b unknown_commands=0
2026-12-03 14:33:37 UTC  DONE  all conditions hold
2026-12-03 14:43:35 UTC  DONE  all conditions hold
2026-12-03 14:45:31 UTC  DONE  all conditions hold
```
