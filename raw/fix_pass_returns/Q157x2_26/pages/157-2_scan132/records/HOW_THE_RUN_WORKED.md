# How the run worked: Q157x2_26_157-2_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_26_157-2_132

Page: cote 157-2, scan 132. Written by tools/done.py from out/progress.log, 2026-12-03 16:10:08 UTC.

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
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:03:20 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=20
2026-12-03 16:04:21 UTC  CROP  P01 P01_c01.jpg scan_box=572,205,1010,344 size=700x222
2026-12-03 16:04:22 UTC  CROP  P05 P05_c01.jpg scan_box=628,739,843,828 size=700x290
2026-12-03 16:04:22 UTC  CROP  P14 P14_c01.jpg scan_box=937,1695,1040,1762 size=700x455
2026-12-03 16:04:23 UTC  CROP  P18 P18_c01.jpg scan_box=370,1956,472,2039 size=700x570
2026-12-03 16:04:23 UTC  CROP  P19 P19_c01.jpg scan_box=373,2177,453,2232 size=700x481
2026-12-03 16:04:24 UTC  CROP  P20 P20_c01.jpg scan_box=1037,2197,1327,2299 size=700x246
2026-12-03 16:04:24 UTC  CROP  P20 P20_c02.jpg scan_box=1308,2227,1540,2297 size=700x211
2026-12-03 16:04:25 UTC  CROP  P20 P20_c03.jpg scan_box=1533,2214,1646,2296 size=700x508
2026-12-03 16:04:25 UTC  CROP  X01 X01_c01.jpg scan_box=1194,2051,1281,2133 size=700x660 on=G05
2026-12-03 16:05:40 UTC  READINGS  places=6 letters=6 seen_sha256=6d346b2402e3cc64cdf98cacdc3ce4e1bef94bc2a30a370eca50f5a694e0c6ed
2026-12-03 16:09:49 UTC  APPLY  places=6 changed=4 page_sha256=59b1a312efc0d6b291d231ecce5d1c04e55b7a7a0cff8decae97a4e51e63f4f6 answers_sha256=7a5216d30302c9c9a503961d6034c88d0166a20e187bffb7a5f0c1892e480843 unknown_commands=0
2026-12-03 16:09:49 UTC  DONE  all conditions hold
2026-12-03 16:10:08 UTC  DONE  all conditions hold
```
