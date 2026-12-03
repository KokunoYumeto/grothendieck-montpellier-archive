# How the run worked: Q157x2_03_157-2_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_03_157-2_013

Page: cote 157-2, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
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
| INK | 2 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:39:05 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=11
2026-12-03 18:39:45 UTC  CROP  P01 P01_c01.jpg scan_box=231,174,469,266 size=700x271
2026-12-03 18:39:45 UTC  CROP  P01 P01_c02.jpg scan_box=505,172,837,288 size=700x245
2026-12-03 18:39:45 UTC  CROP  P02 P02_c01.jpg scan_box=248,375,317,452 size=627x700
2026-12-03 18:39:45 UTC  CROP  P04 P04_c01.jpg scan_box=712,742,1136,853 size=700x183
2026-12-03 18:39:45 UTC  CROP  P04 P04_c02.jpg scan_box=1177,579,1286,633 size=700x347
2026-12-03 18:39:45 UTC  CROP  P04 P04_c03.jpg scan_box=1438,736,1662,833 size=700x303
2026-12-03 18:39:46 UTC  CROP  P06 P06_c01.jpg scan_box=1186,1200,1535,1329 size=700x259
2026-12-03 18:39:46 UTC  CROP  P08 P08_c01.jpg scan_box=545,1533,998,1655 size=700x189
2026-12-03 18:39:46 UTC  CROP  P10 P10_c01.jpg scan_box=564,1772,966,1857 size=700x148
2026-12-03 18:39:46 UTC  CROP  P10 P10_c02.jpg scan_box=1215,1756,1650,1847 size=700x146
2026-12-03 18:40:10 UTC  CROP  P11 P11_c01.jpg scan_box=223,2024,360,2128 size=700x531 on=page.jpg
2026-12-03 18:40:47 UTC  READINGS  places=7 letters=7 seen_sha256=e3a940821acd5bb983332d392dd3315dc614398d04e034c87e426c8850f78534
2026-12-03 18:42:15 UTC  APPLY  places=7 changed=6 page_sha256=ac49fff22902594a971120ebff22d836d7f1b5267f2f569e2f826c9b8ad328db answers_sha256=d191634cadd9d483579f9328e2fb2aa34f10379a565f9f657475e7ad7065d6c3 unknown_commands=0
2026-12-03 18:42:15 UTC  DONE  all conditions hold
```
