# How the run worked: Q157x5_37_157-5_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_37_157-5_187

Page: cote 157-5, scan 187. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:59 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=13
2026-12-03 20:44:08 UTC  CROP  P01 P01_c01.jpg scan_box=861,123,1146,213 size=700x221
2026-12-03 20:44:09 UTC  CROP  P02 P02_c01.jpg scan_box=527,174,848,324 size=700x327
2026-12-03 20:44:09 UTC  CROP  P04 P04_c01.jpg scan_box=126,423,462,563 size=700x292
2026-12-03 20:44:09 UTC  CROP  P04 P04_c02.jpg scan_box=495,352,1158,517 size=700x174
2026-12-03 20:44:09 UTC  CROP  P04 P04_c03.jpg scan_box=566,457,943,585 size=700x238
2026-12-03 20:44:09 UTC  CROP  P04 P04_c04.jpg scan_box=950,427,1367,572 size=700x243
2026-12-03 20:44:09 UTC  CROP  P05 P05_c01.jpg scan_box=124,694,399,809 size=700x293
2026-12-03 20:44:09 UTC  CROP  P05 P05_c02.jpg scan_box=391,626,1102,793 size=700x164
2026-12-03 20:44:09 UTC  CROP  P07 P07_c01.jpg scan_box=228,844,781,999 size=700x196
2026-12-03 20:44:09 UTC  CROP  P07 P07_c02.jpg scan_box=618,816,1153,951 size=700x177
2026-12-03 20:44:09 UTC  CROP  P08 P08_c01.jpg scan_box=777,866,1159,999 size=700x244
2026-12-03 20:44:09 UTC  CROP  P09 P09_c01.jpg scan_box=1125,856,1332,969 size=700x382
2026-12-03 20:44:09 UTC  CROP  P10 P10_c01.jpg scan_box=913,1208,1211,1339 size=700x308
2026-12-03 20:44:10 UTC  CROP  P12 P12_c01.jpg scan_box=575,1614,1294,1763 size=700x145
2026-12-03 20:44:20 UTC  CROP  P13 P13_c01.jpg scan_box=450,1899,946,2071 size=700x243
2026-12-03 20:44:21 UTC  CROP  P03 P03_c01.jpg scan_box=708,218,1102,321 size=700x183
2026-12-03 20:44:21 UTC  CROP  P11 P11_c01.jpg scan_box=1145,1499,1474,1630 size=700x279
2026-12-03 20:44:33 UTC  READINGS  places=9 letters=9 seen_sha256=3ff394c1803de7872887084f251d7566ac2cdaf950198f00beb2c64e146a4923
2026-12-03 20:45:21 UTC  APPLY  places=9 changed=8 page_sha256=eb1ba6fe55d4f2a040ce734d106536cfd977d34247ef36ff014cef56662db382 answers_sha256=e059bd3fec196088c281053f03a29274076dfb58b83a79d16992ea2aaa2adaac unknown_commands=0
2026-12-03 20:45:21 UTC  DONE  all conditions hold
2026-12-03 20:47:56 UTC  DONE  all conditions hold
```
