# How the run worked: Q157x4_26_157-4_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_26_157-4_131

Page: cote 157-4, scan 131. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:43 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=23
2026-12-03 15:58:58 UTC  CROP  P03 P03_c01.jpg scan_box=463,472,981,540 size=700x92
2026-12-03 15:58:58 UTC  CROP  P07 P07_c01.jpg scan_box=385,685,907,768 size=700x111
2026-12-03 15:58:58 UTC  CROP  P10 P10_c01.jpg scan_box=1254,887,1449,953 size=700x237
2026-12-03 15:58:59 UTC  CROP  P12 P12_c01.jpg scan_box=677,1038,999,1132 size=700x204
2026-12-03 15:58:59 UTC  CROP  P12 P12_c02.jpg scan_box=666,1218,762,1295 size=700x561
2026-12-03 15:58:59 UTC  CROP  P15 P15_c01.jpg scan_box=901,1566,1166,1670 size=700x275
2026-12-03 15:58:59 UTC  CROP  P15 P15_c02.jpg scan_box=1329,1573,1451,1643 size=700x402
2026-12-03 15:59:00 UTC  CROP  P18 P18_c01.jpg scan_box=715,2044,1032,2147 size=700x227
2026-12-03 15:59:00 UTC  CROP  P19 P19_c01.jpg scan_box=364,2156,582,2233 size=700x247
2026-12-03 15:59:00 UTC  CROP  P20 P20_c01.jpg scan_box=633,2184,1000,2273 size=700x170
2026-12-03 15:59:01 UTC  CROP  P21 P21_c01.jpg scan_box=1073,2180,1171,2252 size=700x514
2026-12-03 15:59:01 UTC  CROP  P22 P22_c01.jpg scan_box=252,2285,362,2334 size=700x312
2026-12-03 16:00:46 UTC  READINGS  places=10 letters=10 seen_sha256=9f7bc38d8884f8d8ca278f958268e8ff1fc342df96bb2c892e5962c18c530ef2
2026-12-03 16:04:33 UTC  APPLY  places=10 changed=9 page_sha256=81432a1e9c15434488f74e1d4bd659576d934a9f0f7d3af6d0791c625408922f answers_sha256=520f0683a996d4416ead85258ee9d945ecd50e9cf6ad1b1c0d804189616dfa40 unknown_commands=0
2026-12-03 16:04:33 UTC  DONE  all conditions hold
2026-12-03 16:22:32 UTC  DONE  all conditions hold
```
