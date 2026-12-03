# How the run worked: Q156x7_17_156-7_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_17_156-7_093

Page: cote 156-7, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 14:35:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:31:01 UTC  PLACES  places=11 pictures=4 his=1 placed_by_map=14
2026-12-03 14:32:23 UTC  CROP  P01 P01_c01.jpg scan_box=1478,87,1584,174 size=700x575
2026-12-03 14:32:23 UTC  CROP  P02 P02_c01.jpg scan_box=1272,166,1465,250 size=700x305
2026-12-03 14:32:24 UTC  CROP  P03 P03_c01.jpg scan_box=1466,174,1564,253 size=700x564
2026-12-03 14:32:24 UTC  CROP  P04 P04_c01.jpg scan_box=519,277,623,358 size=700x545
2026-12-03 14:32:24 UTC  CROP  P05 P05_c01.jpg scan_box=933,429,1576,556 size=700x138
2026-12-03 14:32:24 UTC  CROP  P07 P07_c01.jpg scan_box=1348,718,1516,823 size=700x438
2026-12-03 14:32:24 UTC  CROP  P07 P07_c02.jpg scan_box=675,894,942,1068 size=700x456
2026-12-03 14:32:24 UTC  CROP  P10 P10_c01.jpg scan_box=1064,1368,1336,1465 size=700x250
2026-12-03 14:32:25 UTC  CROP  P11 P11_c01.jpg scan_box=765,1498,1098,1633 size=700x284
2026-12-03 14:32:25 UTC  CROP  P12 P12_c01.jpg scan_box=517,1756,745,1884 size=700x393
2026-12-03 14:32:25 UTC  CROP  P12 P12_c02.jpg scan_box=1017,1740,1195,1850 size=700x433
2026-12-03 14:32:25 UTC  CROP  P12 P12_c03.jpg scan_box=1289,1703,1571,1805 size=700x253
2026-12-03 14:32:25 UTC  CROP  P14 P14_c01.jpg scan_box=500,2019,629,2082 size=700x342
2026-12-03 14:32:26 UTC  CROP  P15 P15_c01.jpg scan_box=253,944,355,1031 size=700x597 on=G02
2026-12-03 14:33:41 UTC  READINGS  places=11 letters=19 seen_sha256=b1b3e730ef7a0ba613f7189e680d319eefaca9ba3f7189a1037c100c89c066eb
2026-12-03 14:34:37 UTC  CROP  P11 P11_c02.jpg scan_box=849,1517,915,1607 size=513x700
2026-12-03 14:35:43 UTC  APPLY  places=11 changed=6 page_sha256=8fa780ccbdde6b52d16f23ae927633d58bdc9667120e13c5a1687c4a523b9edc answers_sha256=1d5dd0c7b5cc522dc000019dee501a2bd61f8401876d34a58708cb13d231dea5 unknown_commands=0
2026-12-03 14:35:43 UTC  DONE  all conditions hold
```
