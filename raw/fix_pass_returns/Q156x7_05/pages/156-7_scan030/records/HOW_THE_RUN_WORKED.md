# How the run worked: Q156x7_05_156-7_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_05_156-7_030

Page: cote 156-7, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:44 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=21
2026-12-03 11:47:02 UTC  CROP  P01 P01_c01.jpg scan_box=279,119,409,181 size=700x334
2026-12-03 11:47:02 UTC  CROP  P02 P02_c01.jpg scan_box=644,116,874,178 size=700x189
2026-12-03 11:47:03 UTC  CROP  P04 P04_c01.jpg scan_box=663,195,784,259 size=700x370
2026-12-03 11:47:03 UTC  CROP  P05 P05_c01.jpg scan_box=816,175,1180,263 size=700x169
2026-12-03 11:47:03 UTC  CROP  P08 P08_c01.jpg scan_box=288,441,569,540 size=700x247
2026-12-03 11:47:03 UTC  CROP  P09 P09_c01.jpg scan_box=316,534,646,624 size=700x191
2026-12-03 11:47:03 UTC  CROP  P10 P10_c01.jpg scan_box=798,665,906,751 size=700x557
2026-12-03 11:47:04 UTC  CROP  P11 P11_c01.jpg scan_box=1208,652,1523,723 size=700x158
2026-12-03 11:47:04 UTC  CROP  P12 P12_c01.jpg scan_box=299,915,421,998 size=700x476
2026-12-03 11:47:04 UTC  CROP  P14 P14_c01.jpg scan_box=1013,998,1178,1073 size=700x318
2026-12-03 11:47:04 UTC  CROP  P16 P16_c01.jpg scan_box=490,1208,777,1334 size=700x307
2026-12-03 11:47:04 UTC  CROP  P16 P16_c02.jpg scan_box=1190,1281,1449,1440 size=700x430
2026-12-03 11:47:04 UTC  CROP  P18 P18_c01.jpg scan_box=815,1659,921,1730 size=700x469
2026-12-03 11:47:05 UTC  CROP  P20 P20_c01.jpg scan_box=885,1494,1117,1574 size=700x241 on=G03
2026-12-03 11:47:05 UTC  CROP  P23 P23_c01.jpg scan_box=290,1925,446,1998 size=700x328
2026-12-03 11:47:05 UTC  CROP  P24 P24_c01.jpg scan_box=1162,1856,1651,1966 size=700x157
2026-12-03 11:47:05 UTC  CROP  P27 P27_c01.jpg scan_box=19,1337,409,1771 size=629x700 on=G03
2026-12-03 11:47:05 UTC  CROP  P28 P28_c01.jpg scan_box=80,2085,312,2339 size=639x700 on=G05
2026-12-03 11:48:17 UTC  READINGS  places=22 letters=40 seen_sha256=ae875c168b2bff2f0844652d176c7d62de666ecaef9b2c9b532107b7ae82ac57
2026-12-03 11:49:03 UTC  CROP  P18 P18_c02.jpg scan_box=651,1542,750,1603 size=700x431
2026-12-03 11:49:03 UTC  CROP  P16 P16_c03.jpg scan_box=1181,1162,1292,1225 size=700x397
2026-12-03 11:49:03 UTC  CROP  P16 P16_c04.jpg scan_box=1142,1284,1228,1357 size=700x594
2026-12-03 11:49:03 UTC  CROP  X01 X01_c01.jpg scan_box=743,1652,1070,1728 size=700x163 on=G03
2026-12-03 11:49:03 UTC  CROP  X02 X02_c01.jpg scan_box=616,1983,852,2050 size=700x199 on=G05
2026-12-03 11:51:18 UTC  APPLY  places=22 changed=7 page_sha256=0ccd2234bb13688ebcc38ab0fc9dfc28ed79414c03a37f9d746e08dfc8b67eee answers_sha256=937a954ed57fc84d8ddd713ff21618cf1f4df82b74cfb79cb83df32e12ea34d7 unknown_commands=0
2026-12-03 11:51:18 UTC  DONE  all conditions hold
2026-12-03 12:14:39 UTC  DONE  all conditions hold
```
