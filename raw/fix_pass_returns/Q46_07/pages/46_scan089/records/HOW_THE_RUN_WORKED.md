# How the run worked: Q46_07_46_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_07_46_089

Page: cote 46, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 14:51:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:31:38 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=31
2026-12-03 14:33:54 UTC  CROP  P01 P01_c01.jpg scan_box=466,78,571,138 size=700x400
2026-12-03 14:33:54 UTC  CROP  P02 P02_c01.jpg scan_box=434,139,904,223 size=700x125
2026-12-03 14:33:55 UTC  CROP  P05 P05_c01.jpg scan_box=293,402,886,487 size=700x100
2026-12-03 14:33:55 UTC  CROP  P07 P07_c01.jpg scan_box=1213,393,1322,456 size=700x405
2026-12-03 14:33:55 UTC  CROP  P08 P08_c01.jpg scan_box=292,504,529,583 size=700x233
2026-12-03 14:33:55 UTC  CROP  P09 P09_c01.jpg scan_box=335,798,735,898 size=700x175
2026-12-03 14:33:55 UTC  CROP  P09 P09_c02.jpg scan_box=733,791,1316,897 size=700x127
2026-12-03 14:33:56 UTC  CROP  P14 P14_c01.jpg scan_box=358,1214,523,1307 size=700x395
2026-12-03 14:33:56 UTC  CROP  P17 P17_c01.jpg scan_box=1263,1153,1393,1256 size=700x555
2026-12-03 14:33:56 UTC  CROP  P18 P18_c01.jpg scan_box=1551,1285,1669,1384 size=700x587 on=page.jpg
2026-12-03 14:33:56 UTC  CROP  P19 P19_c01.jpg scan_box=349,1430,473,1506 size=700x429
2026-12-03 14:33:56 UTC  CROP  P22 P22_c01.jpg scan_box=1131,1584,1201,1644 size=700x600
2026-12-03 14:33:57 UTC  CROP  P27 P27_c01.jpg scan_box=834,1789,926,1850 size=700x464
2026-12-03 14:33:57 UTC  CROP  P30 P30_c01.jpg scan_box=420,2032,631,2107 size=700x249
2026-12-03 14:35:06 UTC  READINGS  places=13 letters=25 seen_sha256=5463de620ea7273efc222fb7341b2a066a6a784ac5d25125135468ae0211e67e
2026-12-03 14:37:27 UTC  CROP  X01 X01_c01.jpg scan_box=839,561,1072,642 size=700x243 on=G01
2026-12-03 14:38:26 UTC  CROP  X02 X02_c01.jpg scan_box=531,1305,951,1376 size=700x118 on=G03
2026-12-03 14:42:21 UTC  APPLY  places=13 changed=8 page_sha256=bccfdd0235b66cbb4722ae3518df34b7fb37cbdc8cbe351fe3bc10c6a5b57245 answers_sha256=ae16164d74fa373eef386de473802b406ab7b562fe1af10bff89cb660eee3cc8 unknown_commands=0
2026-12-03 14:42:21 UTC  DONE  all conditions hold
2026-12-03 14:51:03 UTC  DONE  all conditions hold
```
