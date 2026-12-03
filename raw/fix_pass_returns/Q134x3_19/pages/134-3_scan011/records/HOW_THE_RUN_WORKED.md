# How the run worked: Q134x3_19_134-3_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_19_134-3_011

Page: cote 134-3, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:19 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=42
2026-12-03 15:32:07 UTC  CROP  P01 P01_c01.jpg scan_box=231,157,307,217 size=700x553
2026-12-03 15:32:07 UTC  CROP  P05 P05_c01.jpg scan_box=1466,301,1661,380 size=700x284
2026-12-03 15:32:08 UTC  CROP  P16 P16_c01.jpg scan_box=1326,834,1438,908 size=700x462
2026-12-03 15:32:08 UTC  CROP  P19 P19_c01.jpg scan_box=1448,944,1665,1010 size=700x213
2026-12-03 15:32:08 UTC  CROP  P33 P33_c01.jpg scan_box=232,1520,320,1596 size=700x605
2026-12-03 15:32:08 UTC  CROP  P34 P34_c01.jpg scan_box=578,1512,795,1611 size=700x319
2026-12-03 15:32:08 UTC  CROP  P39 P39_c01.jpg scan_box=1525,1898,1665,1961 size=700x315
2026-12-03 15:32:08 UTC  CROP  P43 P43_c01.jpg scan_box=21,1371,237,1707 size=450x700 on=G06
2026-12-03 15:35:38 UTC  READINGS  places=8 letters=8 seen_sha256=2936df10f1c2c5c7f1780db128262e887d076b74125a80d1ddb13faa4fa04b86
2026-12-03 15:38:17 UTC  CROP  P15 P15_c01.jpg scan_box=353,744,667,800 size=700x125 on=G03
2026-12-03 15:38:17 UTC  CROP  P38 P38_c01.jpg scan_box=239,1641,571,1694 size=700x112 on=G06
2026-12-03 15:38:18 UTC  CROP  X02 X02_c01.jpg scan_box=613,1529,688,1593 size=700x597 on=G05
2026-12-03 15:40:18 UTC  CROP  X03 X03_c01.jpg scan_box=527,1637,964,1705 size=700x109 on=G06
2026-12-03 15:41:48 UTC  APPLY  places=8 changed=11 page_sha256=e464ec5af4959a5e719884e6e01a373bfc57af432031981ed7132d154efac7f0 answers_sha256=acfbd9a38803ddb7a756293e903a05dd4ab3f4989ee9fa45cab2a606c0e6d7b9 unknown_commands=0
2026-12-03 15:41:48 UTC  DONE  all conditions hold
2026-12-03 15:55:21 UTC  DONE  all conditions hold
```
