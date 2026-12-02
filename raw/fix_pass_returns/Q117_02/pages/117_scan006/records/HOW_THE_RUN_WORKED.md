# How the run worked: Q117_02_117_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_02_117_006

Page: cote 117, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:38 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=16
2026-12-02 12:39:05 UTC  CROP  P01 P01_c01.jpg scan_box=628,121,846,228 size=700x344
2026-12-02 12:39:05 UTC  CROP  P02 P02_c01.jpg scan_box=1039,184,1229,251 size=700x247
2026-12-02 12:39:05 UTC  CROP  P04 P04_c01.jpg scan_box=510,256,941,339 size=700x135
2026-12-02 12:39:06 UTC  CROP  P05 P05_c01.jpg scan_box=173,479,760,572 size=700x111
2026-12-02 12:39:06 UTC  CROP  P07 P07_c01.jpg scan_box=1237,534,1335,651 size=586x700
2026-12-02 12:39:06 UTC  CROP  P07 P07_c02.jpg scan_box=387,699,750,810 size=700x214
2026-12-02 12:39:06 UTC  CROP  P08 P08_c01.jpg scan_box=175,844,608,961 size=700x189
2026-12-02 12:39:07 UTC  CROP  P10 P10_c01.jpg scan_box=183,1122,542,1203 size=700x158
2026-12-02 12:39:07 UTC  CROP  P11 P11_c01.jpg scan_box=567,1089,893,1189 size=700x215
2026-12-02 12:39:07 UTC  CROP  P12 P12_c01.jpg scan_box=714,1192,835,1290 size=700x567
2026-12-02 12:39:07 UTC  CROP  P12 P12_c02.jpg scan_box=1061,1195,1376,1307 size=700x249
2026-12-02 12:39:08 UTC  CROP  P12 P12_c03.jpg scan_box=1076,1301,1355,1426 size=700x314
2026-12-02 12:39:08 UTC  CROP  P13 P13_c01.jpg scan_box=478,1495,717,1593 size=700x287
2026-12-02 12:39:08 UTC  CROP  P14 P14_c01.jpg scan_box=289,1628,636,1700 size=700x145
2026-12-02 12:39:08 UTC  CROP  P16 P16_c01.jpg scan_box=1151,2196,1298,2292 size=700x457
2026-12-02 12:39:08 UTC  CROP  P17 P17_c01.jpg scan_box=8,144,273,373 size=700x605 on=page.jpg
2026-12-02 12:39:09 UTC  CROP  P18 P18_c01.jpg scan_box=1088,133,1420,202 size=700x145 on=G01
2026-12-02 12:41:22 UTC  READINGS  places=15 letters=30 seen_sha256=76d66c5b2b36a4a820758a43da82e51b2d880bf6db38da52ffec080d6359d4bb
2026-12-02 12:44:42 UTC  CROP  X01 X01_c01.jpg scan_box=324,1128,543,1193 size=700x208 on=G03
2026-12-02 12:48:30 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 12:49:17 UTC  APPLY  places=15 changed=6 page_sha256=57aa12ff28d80dd236ab64ac83e9ef0b19f5956269a24ad87d30614732a9eeb9 answers_sha256=ee591659a417dd55e5e85743716600bca74aa271da032c7a18130be4a14733ca unknown_commands=0
2026-12-02 12:49:17 UTC  DONE  all conditions hold
2026-12-02 12:51:34 UTC  DONE  all conditions hold
```
