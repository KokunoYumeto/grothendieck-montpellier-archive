# How the run worked: Q157x2_83_157-2_414

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_83_157-2_414

Page: cote 157-2, scan 414. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:54 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=34
2026-12-03 15:22:48 UTC  CROP  P01 P01_c01.jpg scan_box=319,103,588,193 size=700x234
2026-12-03 15:22:49 UTC  CROP  P04 P04_c01.jpg scan_box=1310,81,1405,161 size=700x589
2026-12-03 15:22:49 UTC  CROP  P05 P05_c01.jpg scan_box=718,172,805,244 size=700x579
2026-12-03 15:22:50 UTC  CROP  P10 P10_c01.jpg scan_box=725,735,882,853 size=700x526
2026-12-03 15:22:50 UTC  CROP  P12 P12_c01.jpg scan_box=263,859,473,990 size=700x437
2026-12-03 15:22:51 UTC  CROP  P14 P14_c01.jpg scan_box=606,1015,1260,1155 size=700x150
2026-12-03 15:22:51 UTC  CROP  P15 P15_c01.jpg scan_box=269,1215,445,1294 size=700x314
2026-12-03 15:22:52 UTC  CROP  P18 P18_c01.jpg scan_box=294,1458,684,1570 size=700x201
2026-12-03 15:22:52 UTC  CROP  P21 P21_c01.jpg scan_box=293,1712,386,1771 size=700x444
2026-12-03 15:22:53 UTC  CROP  P22 P22_c01.jpg scan_box=415,1685,537,1769 size=700x482
2026-12-03 15:22:53 UTC  CROP  P23 P23_c01.jpg scan_box=883,1626,1224,1711 size=700x174
2026-12-03 15:22:54 UTC  CROP  P25 P25_c01.jpg scan_box=685,1731,1007,1836 size=700x228
2026-12-03 15:22:54 UTC  CROP  P27 P27_c01.jpg scan_box=1116,1803,1406,1900 size=700x234
2026-12-03 15:22:55 UTC  CROP  P35 P35_c01.jpg scan_box=20,210,323,615 size=524x700 on=G01
2026-12-03 15:22:55 UTC  CROP  P35 P35_c02.jpg scan_box=233,20,546,288 size=700x599 on=G01
2026-12-03 15:24:47 UTC  CROP  P35 P35_c03.jpg scan_box=20,20,542,620 size=609x700 on=G01
2026-12-03 15:25:44 UTC  READINGS  places=14 letters=14 seen_sha256=5e075528ab23ef514c482c871e3c63fece683a26499465b77483839cfc892665
2026-12-03 15:27:45 UTC  APPLY  places=14 changed=11 page_sha256=bde8369cd5105b936004290ec895a292ce593769b32ad921776cb78757a19e9c answers_sha256=9fb73e8811b56c116a4f1c4bcd3474ff48faed4af39df4f2f342603d75d58b7b unknown_commands=0
2026-12-03 15:27:45 UTC  DONE  all conditions hold
```
