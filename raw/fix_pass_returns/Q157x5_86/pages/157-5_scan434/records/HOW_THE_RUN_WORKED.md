# How the run worked: Q157x5_86_157-5_434

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_86_157-5_434

Page: cote 157-5, scan 434. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:36 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=15
2026-12-03 15:44:24 UTC  CROP  P01 P01_c01.jpg scan_box=950,87,1039,180 size=670x700
2026-12-03 15:44:24 UTC  CROP  P02 P02_c01.jpg scan_box=1111,86,1199,183 size=635x700
2026-12-03 15:44:24 UTC  CROP  P05 P05_c01.jpg scan_box=763,267,863,343 size=700x532
2026-12-03 15:44:25 UTC  CROP  P06 P06_c01.jpg scan_box=1108,244,1199,333 size=700x685
2026-12-03 15:44:25 UTC  CROP  P08 P08_c01.jpg scan_box=962,327,1185,424 size=700x304
2026-12-03 15:44:25 UTC  CROP  P10 P10_c01.jpg scan_box=237,659,359,764 size=700x602
2026-12-03 15:44:25 UTC  CROP  P11 P11_c01.jpg scan_box=352,593,509,765 size=639x700
2026-12-03 15:44:26 UTC  CROP  P13 P13_c01.jpg scan_box=568,718,817,834 size=700x326
2026-12-03 15:44:26 UTC  CROP  P14 P14_c01.jpg scan_box=243,1626,804,1823 size=700x246
2026-12-03 15:44:26 UTC  CROP  P15 P15_c01.jpg scan_box=450,2125,881,2268 size=700x232
2026-12-03 15:44:26 UTC  CROP  P16 P16_c01.jpg scan_box=21,417,504,863 size=700x646 on=G01
2026-12-03 15:44:27 UTC  CROP  P16 P16_c02.jpg scan_box=0,805,527,1368 size=655x700 on=page.jpg
2026-12-03 15:45:51 UTC  READINGS  places=11 letters=11 seen_sha256=962247ce596e22edd5406d4d5c20130db13abf7c635c4f91abe13939aa97685a
2026-12-03 15:49:09 UTC  CROP  P16 P16_c03.jpg scan_box=115,536,501,975 size=615x700 on=G01
2026-12-03 15:51:43 UTC  APPLY  places=11 changed=9 page_sha256=d5af84a54d60388513554b2af8ea9caef31d9d8d50cd35a36e86d64c8588ed86 answers_sha256=27eedbd7a12137bcd9b5ca0739a573583204738a6a5c3fe8fae2a2e4aa5562b8 unknown_commands=0
2026-12-03 15:51:43 UTC  DONE  all conditions hold
2026-12-03 15:55:55 UTC  DONE  all conditions hold
```
