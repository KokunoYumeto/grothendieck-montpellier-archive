# How the run worked: Q64_29_64_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_29_64_105

Page: cote 64, scan 105. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:57 UTC.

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
| a letter | 2 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:53:36 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=16
2026-12-03 18:06:54 UTC  CROP  P03 P03_c01.jpg scan_box=966,233,1273,366 size=700x303
2026-12-03 18:06:55 UTC  CROP  P04 P04_c01.jpg scan_box=1174,361,1411,470 size=700x322
2026-12-03 18:06:55 UTC  CROP  P06 P06_c01.jpg scan_box=807,467,1112,567 size=700x230
2026-12-03 18:06:55 UTC  CROP  P11 P11_c01.jpg scan_box=359,1492,957,1671 size=700x210
2026-12-03 18:06:56 UTC  CROP  P12 P12_c01.jpg scan_box=373,1667,790,1807 size=700x235
2026-12-03 18:06:56 UTC  CROP  P12 P12_c02.jpg scan_box=871,1649,1164,1771 size=700x291
2026-12-03 18:06:57 UTC  CROP  P13 P13_c01.jpg scan_box=1410,1757,1661,1849 size=700x257
2026-12-03 18:06:57 UTC  CROP  P16 P16_c01.jpg scan_box=692,2214,1039,2313 size=700x200
2026-12-03 18:06:58 UTC  CROP  P07 P07_c01.jpg scan_box=866,556,1152,692 size=700x333
2026-12-03 18:06:58 UTC  CROP  P14 P14_c01.jpg scan_box=482,1965,553,2052 size=571x700
2026-12-03 18:07:04 UTC  CROP  P12 P12_c03.jpg scan_box=603,1710,725,1773 size=700x361
2026-12-03 18:07:56 UTC  READINGS  places=7 letters=14 seen_sha256=6552303e72c8e9a7a6592d953edecf549f03ebfbf747381c71f650147ef37963
2026-12-03 18:09:31 UTC  APPLY  places=7 changed=6 page_sha256=3eb6d4110f4835d1ab5a9698da93439370885111a28b10118753a0cad763212f answers_sha256=7e924cc02e594a72f114c03002fdead106741f8a58dfcf04c4dc89eb5adbcb5e unknown_commands=0
2026-12-03 18:09:32 UTC  DONE  all conditions hold
2026-12-03 18:24:57 UTC  DONE  all conditions hold
```
