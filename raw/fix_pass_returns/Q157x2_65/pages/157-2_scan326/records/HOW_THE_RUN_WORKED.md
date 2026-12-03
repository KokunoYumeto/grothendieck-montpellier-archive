# How the run worked: Q157x2_65_157-2_326

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_65_157-2_326

Page: cote 157-2, scan 326. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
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
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:26 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=13
2026-12-03 15:49:31 UTC  CROP  P01 P01_c01.jpg scan_box=478,163,620,320 size=633x700
2026-12-03 15:49:32 UTC  CROP  P01 P01_c02.jpg scan_box=656,164,786,320 size=583x700
2026-12-03 15:49:32 UTC  CROP  P02 P02_c01.jpg scan_box=638,435,842,524 size=700x305
2026-12-03 15:49:32 UTC  CROP  P02 P02_c02.jpg scan_box=919,438,1123,524 size=700x295
2026-12-03 15:49:32 UTC  CROP  P05 P05_c01.jpg scan_box=853,954,974,1029 size=700x434
2026-12-03 15:49:33 UTC  CROP  P08 P08_c01.jpg scan_box=1091,1393,1163,1452 size=700x574
2026-12-03 15:49:33 UTC  CROP  P09 P09_c01.jpg scan_box=1000,1554,1167,1647 size=700x390
2026-12-03 15:49:33 UTC  CROP  P09 P09_c02.jpg scan_box=1321,1560,1552,1645 size=700x258
2026-12-03 15:49:34 UTC  CROP  P12 P12_c01.jpg scan_box=715,2222,812,2299 size=700x556
2026-12-03 15:49:34 UTC  CROP  X01 X01_c01.jpg scan_box=944,2215,1146,2314 size=700x343 on=G04
2026-12-03 15:51:30 UTC  READINGS  places=6 letters=6 seen_sha256=f6583b5068a4353353b9dcb8240cd32a3ae18e1e148b68aa22cd062da6eb747a
2026-12-03 15:53:05 UTC  APPLY  places=6 changed=5 page_sha256=0f8a7843178b9337a6ba13758dc2013f8ab33bace7727c349e853e7a6ee7b175 answers_sha256=8b620e4d11d1fa6835164c549e75fd4275cf9ddf5575dc2d34aca7259539b8e1 unknown_commands=0
2026-12-03 15:53:05 UTC  DONE  all conditions hold
```
