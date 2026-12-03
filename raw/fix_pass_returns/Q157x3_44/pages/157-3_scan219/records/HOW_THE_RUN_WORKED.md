# How the run worked: Q157x3_44_157-3_219

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_44_157-3_219

Page: cote 157-3, scan 219. Written by tools/done.py from out/progress.log, 2026-12-03 18:35:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:29:22 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=12
2026-12-03 18:30:52 UTC  CROP  P01 P01_c01.jpg scan_box=257,357,369,430 size=700x456
2026-12-03 18:30:52 UTC  CROP  P02 P02_c01.jpg scan_box=930,321,1035,390 size=700x460
2026-12-03 18:30:52 UTC  CROP  P03 P03_c01.jpg scan_box=456,400,702,506 size=700x302
2026-12-03 18:30:52 UTC  CROP  P08 P08_c01.jpg scan_box=380,1668,573,1770 size=700x370
2026-12-03 18:30:52 UTC  CROP  P09 P09_c01.jpg scan_box=517,1761,767,1874 size=700x316
2026-12-03 18:30:52 UTC  CROP  P09 P09_c02.jpg scan_box=1017,1720,1491,1831 size=700x164
2026-12-03 18:30:52 UTC  CROP  P11 P11_c01.jpg scan_box=279,2231,406,2311 size=700x441
2026-12-03 18:30:53 UTC  CROP  P13 P13_c01.jpg scan_box=19,885,614,1280 size=700x465 on=page.jpg
2026-12-03 18:30:53 UTC  CROP  P13 P13_c02.jpg scan_box=7,1212,546,1603 size=700x508 on=page.jpg
2026-12-03 18:32:06 UTC  CROP  P13 P13_c03.jpg scan_box=0,1555,498,1926 size=700x521 on=page.jpg
2026-12-03 18:33:08 UTC  READINGS  places=7 letters=7 seen_sha256=5e16ab5f4a1a25ba88513e5161c23260032ee455bfec5b194f7db8924258f078
2026-12-03 18:35:18 UTC  APPLY  places=7 changed=5 page_sha256=7c6d3f5d8e0875790a7b8157f6aa34c9dcc364295859b31f5597e98b780b6ba9 answers_sha256=84e68d7d71fcae1dae254d452f83f7b913b7a4ea8d0d1f29cb5fdd3129514457 unknown_commands=0
2026-12-03 18:35:18 UTC  DONE  all conditions hold
```
