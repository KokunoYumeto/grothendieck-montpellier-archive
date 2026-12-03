# How the run worked: Q157x3_14_157-3_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_14_157-3_068

Page: cote 157-3, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:03 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=30
2026-12-03 15:54:18 UTC  CROP  P04 P04_c01.jpg scan_box=949,358,1030,403 size=700x389
2026-12-03 15:54:19 UTC  CROP  P07 P07_c01.jpg scan_box=572,523,686,598 size=700x461
2026-12-03 15:54:19 UTC  CROP  P07 P07_c02.jpg scan_box=1100,632,1434,702 size=700x147
2026-12-03 15:54:19 UTC  CROP  P07 P07_c03.jpg scan_box=1134,596,1277,643 size=700x230
2026-12-03 15:54:19 UTC  CROP  P11 P11_c01.jpg scan_box=1006,987,1073,1037 size=700x522
2026-12-03 15:54:20 UTC  CROP  P12 P12_c01.jpg scan_box=1246,966,1370,1044 size=700x440
2026-12-03 15:54:20 UTC  CROP  P17 P17_c01.jpg scan_box=910,1253,1004,1325 size=700x536
2026-12-03 15:54:20 UTC  CROP  P17 P17_c02.jpg scan_box=501,1343,607,1402 size=700x390
2026-12-03 15:54:20 UTC  CROP  P26 P26_c01.jpg scan_box=611,2022,751,2092 size=700x350
2026-12-03 15:54:20 UTC  CROP  P27 P27_c01.jpg scan_box=382,2120,534,2176 size=700x258
2026-12-03 15:54:21 UTC  CROP  P28 P28_c01.jpg scan_box=931,2064,1100,2125 size=700x253
2026-12-03 15:55:15 UTC  READINGS  places=8 letters=8 seen_sha256=03bb8de2fb7fd64a9031e7ac80f241ce25d27456fb1dc9238e562336c1597599
2026-12-03 15:56:52 UTC  CROP  P04 P04_c02.jpg scan_box=1073,335,1269,419 size=700x300
2026-12-03 15:57:55 UTC  APPLY  places=8 changed=5 page_sha256=bf4092dbdcfea3f2a80797e1c21bca74d7453bd55fd1488d7be76a554bacc8ef answers_sha256=79179e01d15c031e5b359830d338d5d8029ce786401ceccebb89e06a4b856c34 unknown_commands=0
2026-12-03 15:57:55 UTC  DONE  all conditions hold
```
