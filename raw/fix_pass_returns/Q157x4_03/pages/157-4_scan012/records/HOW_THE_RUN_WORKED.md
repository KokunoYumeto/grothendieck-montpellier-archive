# How the run worked: Q157x4_03_157-4_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_03_157-4_012

Page: cote 157-4, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:21 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=14
2026-12-03 15:22:38 UTC  CROP  P01 P01_c01.jpg scan_box=703,154,1322,279 size=700x141
2026-12-03 15:22:39 UTC  CROP  P02 P02_c01.jpg scan_box=320,431,392,508 size=655x700
2026-12-03 15:22:40 UTC  CROP  P07 P07_c01.jpg scan_box=893,849,1131,947 size=700x288
2026-12-03 15:22:41 UTC  CROP  P09 P09_c01.jpg scan_box=345,972,670,1120 size=700x319
2026-12-03 15:22:41 UTC  CROP  P11 P11_c01.jpg scan_box=1541,1896,1660,1974 size=700x459
2026-12-03 15:22:42 UTC  CROP  P13 P13_c01.jpg scan_box=617,2122,753,2217 size=700x489
2026-12-03 15:22:42 UTC  CROP  P14 P14_c01.jpg scan_box=902,2252,1014,2324 size=700x450
2026-12-03 15:24:03 UTC  CROP  P09 P09_c02.jpg scan_box=586,956,842,1085 size=700x353
2026-12-03 15:24:46 UTC  READINGS  places=7 letters=7 seen_sha256=aa1a672186a1e3963ac18e4c8d92a377c8c5739ccb9bbaccafb41a46d5a54821
2026-12-03 15:25:55 UTC  CROP  P13 P13_c02.jpg scan_box=526,2116,618,2190 size=700x563
2026-12-03 15:25:57 UTC  READINGS  places=7 letters=7 seen_sha256=f5de7c54151575f7980f75e20eaf61433c088ccecacb45756c4e1e9920715bc1
2026-12-03 15:27:59 UTC  APPLY  places=7 changed=4 page_sha256=db6f1ee58f18edc96d3e1271acf4bc843bca88fd6b426628e4e8c232a2ed3ff3 answers_sha256=f4323f37ed4d5b8c532c4bb0d4d0f44eaa6fadde7ec172451a048802a8172210 unknown_commands=0
2026-12-03 15:27:59 UTC  DONE  all conditions hold
```
