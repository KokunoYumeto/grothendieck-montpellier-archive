# How the run worked: Q157x2_41_157-2_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_41_157-2_204

Page: cote 157-2, scan 204. Written by tools/done.py from out/progress.log, 2026-12-03 18:17:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:24 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=12
2026-12-03 18:14:11 UTC  CROP  P01 P01_c01.jpg scan_box=223,78,506,186 size=700x267
2026-12-03 18:14:11 UTC  CROP  P02 P02_c01.jpg scan_box=790,106,1007,193 size=700x281
2026-12-03 18:14:11 UTC  CROP  P03 P03_c01.jpg scan_box=545,215,762,314 size=700x319
2026-12-03 18:14:11 UTC  CROP  P05 P05_c01.jpg scan_box=691,849,1058,1027 size=700x340 on=G02
2026-12-03 18:14:12 UTC  CROP  P06 P06_c01.jpg scan_box=605,1465,880,1589 size=700x316
2026-12-03 18:14:12 UTC  CROP  P07 P07_c01.jpg scan_box=486,1645,835,1782 size=700x275
2026-12-03 18:14:12 UTC  CROP  P07 P07_c02.jpg scan_box=1016,1645,1265,1760 size=700x323
2026-12-03 18:14:12 UTC  CROP  P08 P08_c01.jpg scan_box=983,1763,1105,1859 size=700x551
2026-12-03 18:14:12 UTC  CROP  P09 P09_c01.jpg scan_box=667,1860,931,1970 size=700x292
2026-12-03 18:14:12 UTC  CROP  P12 P12_c01.jpg scan_box=530,2161,718,2278 size=700x436
2026-12-03 18:14:13 UTC  CROP  P12 P12_c02.jpg scan_box=1179,2120,1362,2243 size=700x470
2026-12-03 18:15:40 UTC  READINGS  places=8 letters=8 seen_sha256=bf1de419eb43014d4649d5d370da635b64b971d9433c9fea34357b2ec6131b51
2026-12-03 18:17:25 UTC  APPLY  places=8 changed=7 page_sha256=95a89f925d1ca774b075a2bd67962bbcaf3a16f90f19a8d23111a8ab6c9fd7c0 answers_sha256=62be83adadc2b13c2c506f4f6ded573edb91e9b9876fb5bcbf9b3cc07e1ffb60 unknown_commands=0
2026-12-03 18:17:25 UTC  DONE  all conditions hold
```
