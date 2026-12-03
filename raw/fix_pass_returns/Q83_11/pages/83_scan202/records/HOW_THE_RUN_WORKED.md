# How the run worked: Q83_11_83_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_11_83_202

Page: cote 83, scan 202. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:22 UTC  PLACES  places=15 pictures=8 his=0 placed_by_map=43
2026-12-03 15:26:22 UTC  CROP  P01 P01_c01.jpg scan_box=290,2127,702,2224 size=700x165 on=G08
2026-12-03 15:26:22 UTC  CROP  P04 P04_c01.jpg scan_box=1357,2074,1443,2138 size=700x521 on=G08
2026-12-03 15:26:22 UTC  CROP  P05 P05_c01.jpg scan_box=1120,2076,1189,2133 size=700x578 on=G08
2026-12-03 15:26:22 UTC  CROP  P06 P06_c01.jpg scan_box=784,2069,975,2125 size=700x205 on=G08
2026-12-03 15:26:23 UTC  CROP  P10 P10_c01.jpg scan_box=756,1967,833,2022 size=700x500 on=G08
2026-12-03 15:26:23 UTC  CROP  P17 P17_c01.jpg scan_box=46,1624,129,1674 size=700x422 on=G06
2026-12-03 15:26:23 UTC  CROP  P26 P26_c01.jpg scan_box=482,1207,578,1250 size=700x314 on=G04
2026-12-03 15:26:24 UTC  CROP  P27 P27_c01.jpg scan_box=953,1146,1034,1200 size=700x467 on=G04
2026-12-03 15:26:24 UTC  CROP  P28 P28_c01.jpg scan_box=436,1156,739,1216 size=700x139 on=G04
2026-12-03 15:26:24 UTC  CROP  P33 P33_c01.jpg scan_box=597,1046,739,1096 size=700x246 on=G04
2026-12-03 15:26:24 UTC  CROP  P36 P36_c01.jpg scan_box=10,887,312,944 size=700x132 on=G03
2026-12-03 15:26:25 UTC  CROP  P38 P38_c01.jpg scan_box=804,410,877,476 size=700x633 on=G02
2026-12-03 15:26:25 UTC  CROP  P39 P39_c01.jpg scan_box=598,411,781,486 size=700x287 on=G02
2026-12-03 15:26:25 UTC  CROP  P40 P40_c01.jpg scan_box=672,245,802,319 size=700x398 on=G01
2026-12-03 15:26:25 UTC  CROP  P41 P41_c01.jpg scan_box=48,253,513,299 size=700x69 on=G01
2026-12-03 15:28:08 UTC  READINGS  places=15 letters=15 seen_sha256=df5b5eb9c1ff4a0ae7a9da983cb984ab9216fa4198d830222637abe159fe4e91
2026-12-03 15:28:38 UTC  CROP  X01 X01_c01.jpg scan_box=545,253,672,307 size=700x298 on=G01
2026-12-03 15:28:39 UTC  CROP  X02 X02_c01.jpg scan_box=961,365,1080,411 size=700x271 on=G01
2026-12-03 15:30:28 UTC  APPLY  places=15 changed=15 page_sha256=2b5a3d1d024ef06ad9029022e528a6a0df74af9341846ea000951df504fe6011 answers_sha256=52388a2bab6b103ada23884415e4404a494ccb1e8d29c71dafef1709f34499ab unknown_commands=0
2026-12-03 15:30:28 UTC  DONE  all conditions hold
```
