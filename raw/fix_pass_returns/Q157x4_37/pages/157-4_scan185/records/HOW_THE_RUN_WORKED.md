# How the run worked: Q157x4_37_157-4_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_37_157-4_185

Page: cote 157-4, scan 185. Written by tools/done.py from out/progress.log, 2026-12-03 19:10:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:02:17 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=27
2026-12-03 19:03:24 UTC  CROP  P01 P01_c01.jpg scan_box=702,30,774,88 size=700x564
2026-12-03 19:03:24 UTC  CROP  P02 P02_c01.jpg scan_box=517,75,600,146 size=700x599
2026-12-03 19:03:24 UTC  CROP  P02 P02_c02.jpg scan_box=798,57,889,134 size=700x592
2026-12-03 19:03:24 UTC  CROP  P04 P04_c01.jpg scan_box=192,168,325,251 size=700x437
2026-12-03 19:03:25 UTC  CROP  P05 P05_c01.jpg scan_box=575,138,658,239 size=575x700
2026-12-03 19:03:25 UTC  CROP  P06 P06_c01.jpg scan_box=788,147,1047,225 size=700x211
2026-12-03 19:03:25 UTC  CROP  P09 P09_c01.jpg scan_box=296,387,470,475 size=700x354
2026-12-03 19:03:25 UTC  CROP  P13 P13_c01.jpg scan_box=1263,498,1382,578 size=700x471
2026-12-03 19:03:25 UTC  CROP  P15 P15_c01.jpg scan_box=447,800,583,886 size=700x443
2026-12-03 19:03:25 UTC  CROP  P18 P18_c01.jpg scan_box=901,1098,1326,1225 size=700x209
2026-12-03 19:03:26 UTC  CROP  P19 P19_c01.jpg scan_box=1165,1415,1537,1527 size=700x211
2026-12-03 19:03:26 UTC  CROP  P19 P19_c02.jpg scan_box=263,1579,415,1689 size=700x507
2026-12-03 19:03:26 UTC  CROP  P23 P23_c01.jpg scan_box=258,2128,781,2267 size=700x186
2026-12-03 19:04:39 UTC  READINGS  places=11 letters=11 seen_sha256=ea3e81a69723325d1261182391a44d8f37cb95033d87737ba78558b14e4c5c87
2026-12-03 19:07:53 UTC  CROP  X01 X01_c01.jpg scan_box=811,217,965,313 size=700x436 on=G01
2026-12-03 19:07:53 UTC  CROP  X02 X02_c01.jpg scan_box=538,459,685,563 size=700x495 on=G02
2026-12-03 19:07:53 UTC  CROP  X03 X03_c01.jpg scan_box=244,1506,415,1618 size=700x458 on=G04
2026-12-03 19:07:54 UTC  CROP  X04 X04_c01.jpg scan_box=275,249,357,331 size=700x700 on=G02
2026-12-03 19:07:54 UTC  CROP  X05 X05_c01.jpg scan_box=605,858,710,937 size=700x527 on=G03
2026-12-03 19:10:14 UTC  APPLY  places=11 changed=13 page_sha256=3f8fcd2834aef3b94f3f22ab3970a2fd355701d4601f01941f770c7ad8722ffe answers_sha256=d569ac7e9166e722da183b2e6cddadbd661b420fe755761f3cdee3334c7d53f9 unknown_commands=0
2026-12-03 19:10:15 UTC  DONE  all conditions hold
```
