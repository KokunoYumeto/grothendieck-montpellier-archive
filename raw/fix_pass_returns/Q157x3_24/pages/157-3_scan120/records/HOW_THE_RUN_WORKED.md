# How the run worked: Q157x3_24_157-3_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_24_157-3_120

Page: cote 157-3, scan 120. Written by tools/done.py from out/progress.log, 2026-12-03 17:14:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:09:04 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=20
2026-12-03 17:09:57 UTC  CROP  P04 P04_c01.jpg scan_box=1281,403,1499,485 size=700x263
2026-12-03 17:09:57 UTC  CROP  P05 P05_c01.jpg scan_box=1222,452,1460,566 size=700x335
2026-12-03 17:09:58 UTC  CROP  P06 P06_c01.jpg scan_box=604,686,1137,792 size=700x139
2026-12-03 17:09:58 UTC  CROP  P07 P07_c01.jpg scan_box=241,918,568,998 size=700x171
2026-12-03 17:09:58 UTC  CROP  P09 P09_c01.jpg scan_box=454,1058,1056,1163 size=700x122
2026-12-03 17:09:58 UTC  CROP  P09 P09_c02.jpg scan_box=1185,1029,1666,1155 size=700x183
2026-12-03 17:09:58 UTC  CROP  P12 P12_c01.jpg scan_box=416,1518,616,1636 size=700x413
2026-12-03 17:09:59 UTC  CROP  P14 P14_c01.jpg scan_box=1333,1590,1611,1668 size=700x196
2026-12-03 17:09:59 UTC  CROP  P16 P16_c01.jpg scan_box=648,1861,1234,2000 size=700x166
2026-12-03 17:09:59 UTC  CROP  P17 P17_c01.jpg scan_box=988,2074,1099,2170 size=700x605
2026-12-03 17:09:59 UTC  CROP  P20 P20_c01.jpg scan_box=1277,2149,1610,2249 size=700x210
2026-12-03 17:09:59 UTC  CROP  X01 X01_c01.jpg scan_box=730,636,823,693 size=700x429 on=G02
2026-12-03 17:10:00 UTC  CROP  X02 X02_c01.jpg scan_box=236,2188,500,2290 size=700x270 on=G05
2026-12-03 17:11:14 UTC  READINGS  places=10 letters=10 seen_sha256=fb35453208f1a53544d49563c16a67feea736fcd9f4acacbeeab0873af62c42c
2026-12-03 17:13:12 UTC  CROP  X03 X03_c01.jpg scan_box=601,2098,828,2182 size=700x259 on=G05
2026-12-03 17:13:13 UTC  CROP  X04 X04_c01.jpg scan_box=712,2169,839,2259 size=700x496 on=G05
2026-12-03 17:14:27 UTC  APPLY  places=10 changed=11 page_sha256=bfb7c3756a3b5f14f28f9b78de1c4c30a7dee14fcd4b9b065e315c46e2f331e4 answers_sha256=d720080f47390756567d3d94f18686feff9b2f531eb51752655d0c60dfbfa721 unknown_commands=0
2026-12-03 17:14:27 UTC  DONE  all conditions hold
```
