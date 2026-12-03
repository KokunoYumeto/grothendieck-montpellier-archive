# How the run worked: Q157x3_21_157-3_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_21_157-3_106

Page: cote 157-3, scan 106. Written by tools/done.py from out/progress.log, 2026-12-03 17:31:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:23:30 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=30
2026-12-03 17:24:31 UTC  CROP  P01 P01_c01.jpg scan_box=713,43,788,112 size=700x644
2026-12-03 17:24:32 UTC  CROP  P02 P02_c01.jpg scan_box=426,112,516,201 size=700x692
2026-12-03 17:24:32 UTC  CROP  P03 P03_c01.jpg scan_box=925,113,995,183 size=700x700
2026-12-03 17:24:32 UTC  CROP  P07 P07_c01.jpg scan_box=860,284,1074,336 size=700x170
2026-12-03 17:24:32 UTC  CROP  P08 P08_c01.jpg scan_box=605,418,783,527 size=700x429
2026-12-03 17:24:32 UTC  CROP  P08 P08_c02.jpg scan_box=1093,385,1220,496 size=700x612
2026-12-03 17:24:32 UTC  CROP  P09 P09_c01.jpg scan_box=613,604,931,721 size=700x258
2026-12-03 17:24:33 UTC  CROP  P09 P09_c02.jpg scan_box=1384,582,1654,731 size=700x386
2026-12-03 17:24:33 UTC  CROP  P10 P10_c01.jpg scan_box=1079,690,1405,810 size=700x258
2026-12-03 17:24:33 UTC  CROP  P15 P15_c01.jpg scan_box=1003,1148,1285,1244 size=700x238
2026-12-03 17:24:33 UTC  CROP  P17 P17_c01.jpg scan_box=1350,1192,1511,1278 size=700x374
2026-12-03 17:24:33 UTC  CROP  P18 P18_c01.jpg scan_box=722,1314,861,1405 size=700x458
2026-12-03 17:24:34 UTC  CROP  P26 P26_c01.jpg scan_box=1257,1753,1348,1831 size=700x600
2026-12-03 17:24:34 UTC  CROP  P27 P27_c01.jpg scan_box=748,1877,988,1966 size=700x260
2026-12-03 17:24:34 UTC  CROP  P29 P29_c01.jpg scan_box=1331,1892,1534,2021 size=700x445
2026-12-03 17:25:51 UTC  CROP  P12 P12_c01.jpg scan_box=683,1091,802,1209 size=700x694
2026-12-03 17:26:28 UTC  READINGS  places=13 letters=13 seen_sha256=3df17ad3f85941d1cdb0be07fc2451aa25cded07f2b2b437a89b2dc18c425105
2026-12-03 17:29:22 UTC  CROP  P30 P30_c01.jpg scan_box=785,2045,900,2236 size=421x700
2026-12-03 17:31:05 UTC  APPLY  places=13 changed=10 page_sha256=0b8c4e868e9677e01c12b4f11bbda5e1a5ba1d069fe674710729ab8cb87e798e answers_sha256=9d9ff7968f0d078aab9dbc6890316a525b70fc13607a03e133f811e249d16b63 unknown_commands=0
2026-12-03 17:31:05 UTC  DONE  all conditions hold
2026-12-03 17:31:46 UTC  DONE  all conditions hold
```
