# How the run worked: Q157x5_51_157-5_255

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_51_157-5_255

Page: cote 157-5, scan 255. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:46 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=23
2026-12-03 15:32:40 UTC  CROP  P02 P02_c01.jpg scan_box=787,231,913,298 size=700x372
2026-12-03 15:32:40 UTC  CROP  P03 P03_c01.jpg scan_box=248,392,474,513 size=700x375
2026-12-03 15:32:41 UTC  CROP  P06 P06_c01.jpg scan_box=257,607,453,685 size=700x279
2026-12-03 15:32:41 UTC  CROP  P09 P09_c01.jpg scan_box=1417,610,1656,719 size=700x319
2026-12-03 15:32:41 UTC  CROP  P10 P10_c01.jpg scan_box=1183,839,1337,917 size=700x355
2026-12-03 15:32:42 UTC  CROP  P12 P12_c01.jpg scan_box=502,1027,1028,1130 size=700x137
2026-12-03 15:32:42 UTC  CROP  P12 P12_c02.jpg scan_box=1078,939,1668,1083 size=700x171
2026-12-03 15:32:42 UTC  CROP  P19 P19_c01.jpg scan_box=481,1911,863,2040 size=700x236
2026-12-03 15:32:42 UTC  CROP  P22 P22_c01.jpg scan_box=1411,1947,1502,2026 size=700x608
2026-12-03 15:34:04 UTC  READINGS  places=8 letters=8 seen_sha256=625b3a6635e97ebf55827e734032ebaf4da9b728301a9f47a4ecf90d439d5db8
2026-12-03 15:35:27 UTC  CROP  P19 P19_c02.jpg scan_box=292,1982,436,2062 size=700x389
2026-12-03 15:37:10 UTC  APPLY  places=8 changed=7 page_sha256=4d2ad9878c8f102f2590d3d6a77f61b347c6dada1344378e35fb608161b573ca answers_sha256=2fcc851a1190ad50c2253c157ef20e2201cde0be2f8930abe5c2c0e2a10a3049 unknown_commands=0
2026-12-03 15:37:11 UTC  DONE  all conditions hold
```
