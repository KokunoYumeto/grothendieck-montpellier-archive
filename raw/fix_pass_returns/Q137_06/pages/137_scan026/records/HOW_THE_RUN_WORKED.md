# How the run worked: Q137_06_137_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_06_137_026

Page: cote 137, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:32:19 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=19
2026-12-03 14:33:51 UTC  CROP  P01 P01_c01.jpg scan_box=554,92,873,184 size=700x202
2026-12-03 14:33:51 UTC  CROP  P01 P01_c02.jpg scan_box=633,512,890,610 size=700x267
2026-12-03 14:33:51 UTC  CROP  P02 P02_c01.jpg scan_box=1244,189,1481,315 size=700x372 on=page.jpg
2026-12-03 14:33:51 UTC  CROP  P03 P03_c01.jpg scan_box=1118,613,1239,695 size=700x474
2026-12-03 14:33:51 UTC  CROP  P03 P03_c02.jpg scan_box=1270,604,1514,834 size=700x660 on=page.jpg
2026-12-03 14:33:52 UTC  CROP  P04 P04_c01.jpg scan_box=925,766,1078,833 size=700x307
2026-12-03 14:33:52 UTC  CROP  P05 P05_c01.jpg scan_box=336,746,425,831 size=700x669
2026-12-03 14:33:52 UTC  CROP  P06 P06_c01.jpg scan_box=386,909,629,1041 size=700x380
2026-12-03 14:33:52 UTC  CROP  P06 P06_c02.jpg scan_box=640,903,831,1056 size=700x561
2026-12-03 14:33:52 UTC  CROP  P07 P07_c01.jpg scan_box=342,1252,679,1329 size=700x160
2026-12-03 14:33:52 UTC  CROP  P08 P08_c01.jpg scan_box=767,1259,843,1316 size=700x525
2026-12-03 14:33:52 UTC  CROP  P09 P09_c01.jpg scan_box=1046,1202,1378,1327 size=700x264
2026-12-03 14:33:53 UTC  CROP  P10 P10_c01.jpg scan_box=760,1336,1152,1428 size=700x164
2026-12-03 14:33:53 UTC  CROP  P11 P11_c01.jpg scan_box=359,1424,742,1518 size=700x172
2026-12-03 14:33:53 UTC  CROP  P12 P12_c01.jpg scan_box=797,1414,1101,1501 size=700x200
2026-12-03 14:33:53 UTC  CROP  P12 P12_c02.jpg scan_box=1135,1412,1326,1484 size=700x264
2026-12-03 14:33:53 UTC  CROP  P14 P14_c01.jpg scan_box=1231,1515,1338,1580 size=700x425
2026-12-03 14:33:53 UTC  CROP  P16 P16_c01.jpg scan_box=782,1692,880,1769 size=700x550
2026-12-03 14:33:54 UTC  CROP  P17 P17_c01.jpg scan_box=462,1774,712,1872 size=700x274
2026-12-03 14:33:54 UTC  CROP  P19 P19_c01.jpg scan_box=1038,1936,1394,2064 size=700x252
2026-12-03 14:33:54 UTC  CROP  P19 P19_c02.jpg scan_box=1147,2010,1477,2127 size=700x248
2026-12-03 14:35:43 UTC  READINGS  places=16 letters=32 seen_sha256=1782b0f5b0d031bc06a39ce65cc412fc354b53af8e03bc2ecae12660a67ea71c
2026-12-03 14:38:04 UTC  CROP  P01 P01_c03.jpg scan_box=1040,77,1485,193 size=700x182 on=page.jpg
2026-12-03 14:38:04 UTC  CROP  P03 P03_c03.jpg scan_box=1204,624,1337,705 size=700x426
2026-12-03 14:38:04 UTC  CROP  P06 P06_c03.jpg scan_box=917,915,1073,1056 size=700x633
2026-12-03 14:38:04 UTC  CROP  X01 X01_c01.jpg scan_box=611,349,909,437 size=700x207 on=G01
2026-12-03 14:42:18 UTC  APPLY  places=16 changed=13 page_sha256=7940f8cf7bd67d62fd1c6799271030bc550ba4583111ceb7db6b80c5da4b99ba answers_sha256=69e5f3bdbd6971f863aba115487d17e8ef3c2202014cf622233c75a37f1da27d unknown_commands=0
2026-12-03 14:42:19 UTC  DONE  all conditions hold
2026-12-03 14:46:30 UTC  APPLY  places=16 changed=13 page_sha256=cbbd63b70f97f7acbcad8c601b9c3270937219ac8c7a1f269aaef549b885b7fe answers_sha256=cf100f118c1e653b3076284c4e0efcb67d106d3b6377a82d8e36ceedaaab02b2 unknown_commands=0
2026-12-03 14:46:30 UTC  DONE  all conditions hold
2026-12-03 14:47:53 UTC  DONE  all conditions hold
2026-12-03 14:50:22 UTC  DONE  all conditions hold
```
