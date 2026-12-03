# How the run worked: Q157x1_23_157-1_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_23_157-1_113

Page: cote 157-1, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:13 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=11
2026-12-03 15:39:23 UTC  CROP  P01 P01_c01.jpg scan_box=295,74,367,157 size=607x700
2026-12-03 15:39:23 UTC  CROP  P04 P04_c01.jpg scan_box=647,1085,747,1196 size=631x700
2026-12-03 15:39:24 UTC  CROP  P05 P05_c01.jpg scan_box=1054,1076,1338,1175 size=700x244
2026-12-03 15:39:24 UTC  CROP  P06 P06_c01.jpg scan_box=225,1200,504,1289 size=700x223
2026-12-03 15:39:24 UTC  CROP  P10 P10_c01.jpg scan_box=1517,2138,1639,2220 size=700x470
2026-12-03 15:39:24 UTC  CROP  P12 P12_c01.jpg scan_box=38,2260,209,2338 size=700x319 on=G04
2026-12-03 15:40:27 UTC  READINGS  places=6 letters=6 seen_sha256=2b6cdcce016d66963054c702d8a32704f180129c460691f5689e4efa3ca3585a
2026-12-03 15:42:08 UTC  CROP  P12 P12_c02.jpg scan_box=1510,1959,1571,2013 size=700x620 on=G04
2026-12-03 15:42:08 UTC  CROP  P12 P12_c03.jpg scan_box=183,47,223,96 size=571x700 on=page.jpg
2026-12-03 15:42:09 UTC  CROP  X01 X01_c01.jpg scan_box=195,542,646,749 size=700x321 on=page.jpg
2026-12-03 15:44:10 UTC  APPLY  places=6 changed=5 page_sha256=cf564f46526864b701c53030d340d81b971cfb070373698659a8d16ba127a516 answers_sha256=11c4e98399a811e7d34a44a7846c186779bf8528d2a4859b8f919a4a8020f0de unknown_commands=0
2026-12-03 15:44:10 UTC  DONE  all conditions hold
```
