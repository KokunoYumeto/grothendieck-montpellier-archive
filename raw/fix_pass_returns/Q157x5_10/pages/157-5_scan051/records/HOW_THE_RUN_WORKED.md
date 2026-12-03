# How the run worked: Q157x5_10_157-5_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_10_157-5_051

Page: cote 157-5, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:14 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=34
2026-12-03 15:34:57 UTC  CROP  P01 P01_c01.jpg scan_box=683,22,769,97 size=700x610
2026-12-03 15:34:57 UTC  CROP  P02 P02_c01.jpg scan_box=571,159,844,252 size=700x238
2026-12-03 15:34:57 UTC  CROP  P04 P04_c01.jpg scan_box=264,409,535,527 size=700x305
2026-12-03 15:34:58 UTC  CROP  P05 P05_c01.jpg scan_box=855,375,968,466 size=700x564
2026-12-03 15:34:58 UTC  CROP  P08 P08_c01.jpg scan_box=456,630,608,704 size=700x341
2026-12-03 15:34:58 UTC  CROP  P09 P09_c01.jpg scan_box=258,748,388,834 size=700x463
2026-12-03 15:34:59 UTC  CROP  P10 P10_c01.jpg scan_box=651,696,756,781 size=700x567
2026-12-03 15:34:59 UTC  CROP  P11 P11_c01.jpg scan_box=921,649,1156,768 size=700x354
2026-12-03 15:34:59 UTC  CROP  P14 P14_c01.jpg scan_box=648,971,788,1053 size=700x410
2026-12-03 15:35:00 UTC  CROP  P16 P16_c01.jpg scan_box=371,1144,527,1240 size=700x431
2026-12-03 15:35:00 UTC  CROP  P21 P21_c01.jpg scan_box=753,1376,859,1456 size=700x528
2026-12-03 15:35:01 UTC  CROP  P22 P22_c01.jpg scan_box=1050,1373,1384,1497 size=700x260
2026-12-03 15:35:01 UTC  CROP  P24 P24_c01.jpg scan_box=814,1608,1102,1737 size=700x314
2026-12-03 15:35:01 UTC  CROP  P28 P28_c01.jpg scan_box=312,2100,821,2231 size=700x180
2026-12-03 15:35:02 UTC  CROP  P28 P28_c02.jpg scan_box=996,2061,1402,2170 size=700x188
2026-12-03 15:35:02 UTC  CROP  P29 P29_c01.jpg scan_box=1448,2045,1571,2134 size=700x507
2026-12-03 15:35:03 UTC  CROP  X01 X01_c01.jpg scan_box=609,1150,695,1216 size=700x537 on=G02
2026-12-03 15:37:18 UTC  READINGS  places=15 letters=15 seen_sha256=b0c1593cd0697f2cbee7795230bbc6cbe8f0914a7ac8efabb7468560278f727f
2026-12-03 15:39:03 UTC  CROP  P28 P28_c03.jpg scan_box=763,2107,888,2188 size=700x454
2026-12-03 15:39:04 UTC  CROP  X02 X02_c01.jpg scan_box=601,1223,735,1297 size=700x387 on=G02
2026-12-03 15:40:37 UTC  APPLY  places=15 changed=14 page_sha256=2bf31289c219d3d2552af8b5ff30df0f900d4a4ee5d365d65a1c6c9798b1ca9d answers_sha256=080bd71d6b8176c35180689a1a412cee6f48752c2ac9929c2a038bdf8856087c unknown_commands=0
2026-12-03 15:40:38 UTC  DONE  all conditions hold
2026-12-03 16:05:50 UTC  DONE  all conditions hold
```
