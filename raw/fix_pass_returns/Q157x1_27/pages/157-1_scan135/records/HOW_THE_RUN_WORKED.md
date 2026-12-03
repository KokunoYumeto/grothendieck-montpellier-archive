# How the run worked: Q157x1_27_157-1_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_27_157-1_135

Page: cote 157-1, scan 135. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:58 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-03 20:41:08 UTC  CROP  P01 P01_c01.jpg scan_box=331,178,765,457 size=700x450
2026-12-03 20:41:08 UTC  CROP  P01 P01_c02.jpg scan_box=348,452,755,757 size=700x525
2026-12-03 20:41:08 UTC  CROP  P03 P03_c01.jpg scan_box=1007,169,1462,274 size=700x162
2026-12-03 20:41:08 UTC  CROP  P04 P04_c01.jpg scan_box=1296,249,1665,321 size=700x137
2026-12-03 20:41:08 UTC  CROP  P05 P05_c01.jpg scan_box=1276,299,1492,409 size=700x356
2026-12-03 20:41:08 UTC  CROP  P08 P08_c01.jpg scan_box=879,930,1464,1196 size=700x318
2026-12-03 20:41:08 UTC  CROP  P09 P09_c01.jpg scan_box=643,1272,1188,1798 size=700x676
2026-12-03 20:41:08 UTC  CROP  P10 P10_c01.jpg scan_box=45,1631,768,2248 size=700x597
2026-12-03 20:41:08 UTC  CROP  P11 P11_c01.jpg scan_box=865,1580,1453,1986 size=700x483
2026-12-03 20:41:08 UTC  CROP  P11 P11_c02.jpg scan_box=754,1934,1453,2340 size=700x407
2026-12-03 20:41:17 UTC  CROP  P10 P10_c02.jpg scan_box=444,1650,599,1780 size=700x587
2026-12-03 20:41:35 UTC  READINGS  places=8 letters=8 seen_sha256=6f8bcb3db94d751bb0b52ee5d825655a627a10af4072108f0eb63f42e59f9ebe
2026-12-03 20:41:52 UTC  CROP  X01 X01_c01.jpg scan_box=993,450,1206,623 size=700x569 on=G02
2026-12-03 20:42:21 UTC  APPLY  places=8 changed=7 page_sha256=6177b5c81c16fa9701f537f1c516faaa109707e58dab54e28ded4e29ce32822a answers_sha256=520659b62ac083d3a85ffb0646b322e65213532f2e148a3e6fd145b687ca9665 unknown_commands=0
2026-12-03 20:42:21 UTC  DONE  all conditions hold
2026-12-03 20:45:43 UTC  DONE  all conditions hold
2026-12-03 20:47:31 UTC  DONE  all conditions hold
```
