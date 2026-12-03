# How the run worked: Q157x5_22_157-5_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_22_157-5_114

Page: cote 157-5, scan 114. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:21:07 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=13
2026-12-03 16:22:18 UTC  CROP  P01 P01_c01.jpg scan_box=248,95,346,204 size=629x700
2026-12-03 16:22:18 UTC  CROP  P02 P02_c01.jpg scan_box=1159,70,1582,187 size=700x194
2026-12-03 16:22:18 UTC  CROP  P03 P03_c01.jpg scan_box=287,301,460,413 size=700x453
2026-12-03 16:22:19 UTC  CROP  P04 P04_c01.jpg scan_box=1125,257,1376,359 size=700x284
2026-12-03 16:22:19 UTC  CROP  P05 P05_c01.jpg scan_box=1449,339,1536,461 size=499x700
2026-12-03 16:22:19 UTC  CROP  P07 P07_c01.jpg scan_box=1340,644,1436,731 size=700x634
2026-12-03 16:22:19 UTC  CROP  P08 P08_c01.jpg scan_box=966,768,1137,862 size=700x385
2026-12-03 16:22:19 UTC  CROP  P09 P09_c01.jpg scan_box=807,1230,920,1313 size=700x514
2026-12-03 16:22:19 UTC  CROP  P09 P09_c02.jpg scan_box=854,1326,966,1421 size=700x594
2026-12-03 16:22:20 UTC  CROP  P13 P13_c01.jpg scan_box=1218,2130,1678,2306 size=700x268 on=page.jpg
2026-12-03 16:22:20 UTC  CROP  P14 P14_c01.jpg scan_box=15,243,495,679 size=700x636 on=page.jpg
2026-12-03 16:22:20 UTC  CROP  P14 P14_c02.jpg scan_box=675,2066,1670,2322 size=700x180 on=page.jpg
2026-12-03 16:22:20 UTC  CROP  P06 P06_c01.jpg scan_box=712,688,894,756 size=700x262
2026-12-03 16:24:02 UTC  READINGS  places=10 letters=10 seen_sha256=511b6031d5f51e692375e31a5b2c26bc46a154e4e584d5c1761ff20f51669f6e
2026-12-03 16:26:08 UTC  CROP  P13 P13_c02.jpg scan_box=1474,2146,1678,2238 size=700x316 on=page.jpg
2026-12-03 16:26:08 UTC  CROP  X01 X01_c01.jpg scan_box=1356,1866,1456,1943 size=700x539 on=M01
2026-12-03 16:29:22 UTC  APPLY  places=10 changed=8 page_sha256=9a66bec0b6cb6c68810ca7b76e3e30af6325a051a0182d220105b1e1b57871e1 answers_sha256=bc003aaba4c8179db926073852c4bd61826cc4c13e50668d3843749008f7edc9 unknown_commands=0
2026-12-03 16:29:22 UTC  DONE  all conditions hold
2026-12-03 16:29:52 UTC  DONE  all conditions hold
```
