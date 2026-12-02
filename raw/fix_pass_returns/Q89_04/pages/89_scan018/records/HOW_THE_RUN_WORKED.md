# How the run worked: Q89_04_89_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_04_89_018

Page: cote 89, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:28:22 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=30
2026-12-02 11:30:30 UTC  CROP  P02 P02_c01.jpg scan_box=1003,17,1665,159 size=700x150
2026-12-02 11:30:30 UTC  CROP  P04 P04_c01.jpg scan_box=862,260,1105,380 size=700x346
2026-12-02 11:30:30 UTC  CROP  P05 P05_c01.jpg scan_box=894,323,1155,409 size=700x231
2026-12-02 11:30:30 UTC  CROP  P06 P06_c01.jpg scan_box=1447,273,1630,374 size=700x386
2026-12-02 11:30:30 UTC  CROP  P08 P08_c01.jpg scan_box=1184,422,1324,499 size=700x385
2026-12-02 11:30:30 UTC  CROP  P10 P10_c01.jpg scan_box=885,500,1066,568 size=700x263
2026-12-02 11:30:31 UTC  CROP  P11 P11_c01.jpg scan_box=599,624,797,723 size=700x350
2026-12-02 11:30:31 UTC  CROP  P12 P12_c01.jpg scan_box=1391,669,1463,720 size=700x496
2026-12-02 11:30:31 UTC  CROP  P14 P14_c01.jpg scan_box=1081,710,1188,811 size=700x661
2026-12-02 11:30:31 UTC  CROP  P15 P15_c01.jpg scan_box=444,840,527,924 size=692x700
2026-12-02 11:30:31 UTC  CROP  P17 P17_c01.jpg scan_box=873,995,1203,1059 size=700x136
2026-12-02 11:30:32 UTC  CROP  P18 P18_c01.jpg scan_box=399,1054,481,1118 size=700x546
2026-12-02 11:30:32 UTC  CROP  P20 P20_c01.jpg scan_box=711,1223,1068,1325 size=700x200
2026-12-02 11:30:32 UTC  CROP  P20 P20_c02.jpg scan_box=1368,1234,1659,1332 size=700x236
2026-12-02 11:30:32 UTC  CROP  P21 P21_c01.jpg scan_box=783,1361,988,1429 size=700x232
2026-12-02 11:30:32 UTC  CROP  P23 P23_c01.jpg scan_box=430,1555,849,1643 size=700x147
2026-12-02 11:30:32 UTC  CROP  P25 P25_c01.jpg scan_box=266,1786,511,1858 size=700x206
2026-12-02 11:30:33 UTC  CROP  P26 P26_c01.jpg scan_box=817,1758,907,1835 size=700x599
2026-12-02 11:30:33 UTC  CROP  P27 P27_c01.jpg scan_box=1246,1767,1500,1851 size=700x231
2026-12-02 11:30:33 UTC  CROP  P28 P28_c01.jpg scan_box=263,1870,492,1957 size=700x266
2026-12-02 11:30:33 UTC  CROP  P29 P29_c01.jpg scan_box=437,2049,806,2250 size=700x381
2026-12-02 11:30:33 UTC  CROP  P32 P32_c01.jpg scan_box=15,662,427,997 size=700x569 on=page.jpg
2026-12-02 11:30:34 UTC  CROP  P32 P32_c02.jpg scan_box=15,909,415,1300 size=700x684 on=page.jpg
2026-12-02 11:31:53 UTC  READINGS  places=21 letters=42 seen_sha256=d00f618f922838562c304592aa96081d31a5c35dd28ab87f50a97601ac72b510
2026-12-02 11:33:51 UTC  CROP  P15 P15_c02.jpg scan_box=340,819,557,927 size=700x348 on=M01
2026-12-02 11:33:51 UTC  CROP  P02 P02_c02.jpg scan_box=843,85,1080,168 size=700x245
2026-12-02 11:33:52 UTC  CROP  P20 P20_c03.jpg scan_box=1217,1226,1343,1287 size=700x339
2026-12-02 11:35:58 UTC  APPLY  places=21 changed=7 page_sha256=be66d3bb854169793e8ca29bd68826788fd553a766b7ca57c229dd2de195e0b5 answers_sha256=cc7f7dad1835a9e18981fca1c811b0ccc31de815d45c39cdadc3fe95473d62cd unknown_commands=0
2026-12-02 11:35:58 UTC  DONE  all conditions hold
2026-12-02 12:01:14 UTC  DONE  all conditions hold
```
