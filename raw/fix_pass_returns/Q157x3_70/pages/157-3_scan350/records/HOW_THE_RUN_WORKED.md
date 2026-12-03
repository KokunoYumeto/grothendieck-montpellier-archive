# How the run worked: Q157x3_70_157-3_350

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_70_157-3_350

Page: cote 157-3, scan 350. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:22 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=19
2026-12-03 20:10:31 UTC  CROP  P04 P04_c01.jpg scan_box=486,531,799,750 size=700x490
2026-12-03 20:10:31 UTC  CROP  P12 P12_c01.jpg scan_box=1321,1028,1571,1131 size=700x288
2026-12-03 20:10:31 UTC  CROP  P13 P13_c01.jpg scan_box=1090,1309,1549,1417 size=700x165
2026-12-03 20:10:32 UTC  CROP  P15 P15_c01.jpg scan_box=620,1500,990,1754 size=700x481
2026-12-03 20:10:32 UTC  CROP  P16 P16_c01.jpg scan_box=484,1735,1053,1902 size=700x205
2026-12-03 20:10:32 UTC  CROP  P16 P16_c02.jpg scan_box=981,1704,1639,1935 size=700x246
2026-12-03 20:10:32 UTC  CROP  P17 P17_c01.jpg scan_box=599,2017,1009,2198 size=700x309
2026-12-03 20:10:32 UTC  CROP  P17 P17_c02.jpg scan_box=1232,2040,1459,2188 size=700x456
2026-12-03 20:10:32 UTC  CROP  X01 X01_c01.jpg scan_box=660,1409,918,1521 size=700x304 on=G04
2026-12-03 20:10:48 UTC  READINGS  places=6 letters=6 seen_sha256=2f6c8ad35599f215080e242b69eba4e5da90bfb320c8c732aa0c1f3d7e17df29
2026-12-03 20:11:18 UTC  APPLY  places=6 changed=7 page_sha256=d6d87d6967bd7eeb3edd527285f168e68b024b6f699cc9481a6edca9b79db1eb answers_sha256=20a8f25ff2b248f13c5d064db18ca9a50156181a84be062c8b2b1b47823a0824 unknown_commands=0
2026-12-03 20:11:18 UTC  DONE  all conditions hold
2026-12-03 20:11:23 UTC  APPLY  places=6 changed=6 page_sha256=d243a50afbb1083394c9a3ccc026d1d9789459bdf656f7e46650add90a3aaa63 answers_sha256=3e0f0adb89ffa8904ff1d4012cc0edd6c371f56713497a91dde2908b3386a45d unknown_commands=0
2026-12-03 20:11:23 UTC  DONE  all conditions hold
2026-12-03 20:15:28 UTC  DONE  all conditions hold
```
