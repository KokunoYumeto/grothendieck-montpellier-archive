# How the run worked: Q156x4sm_13_156-5_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4sm_13_156-5_044

Page: cote 156-5, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 16:26:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:57 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=27
2026-12-02 16:03:58 UTC  CROP  P05 P05_c01.jpg scan_box=915,622,1058,694 size=700x352
2026-12-02 16:03:58 UTC  CROP  P09 P09_c01.jpg scan_box=546,819,805,908 size=700x241
2026-12-02 16:03:58 UTC  CROP  P11 P11_c01.jpg scan_box=1077,855,1485,988 size=700x228
2026-12-02 16:03:59 UTC  CROP  P12 P12_c01.jpg scan_box=668,982,798,1096 size=700x614
2026-12-02 16:03:59 UTC  CROP  P17 P17_c01.jpg scan_box=1495,1173,1599,1252 size=700x532
2026-12-02 16:03:59 UTC  CROP  P19 P19_c01.jpg scan_box=800,1420,1371,1516 size=700x118
2026-12-02 16:03:59 UTC  CROP  P21 P21_c01.jpg scan_box=895,1716,1009,1798 size=700x504
2026-12-02 16:03:59 UTC  CROP  P22 P22_c01.jpg scan_box=1316,1675,1610,1784 size=700x260
2026-12-02 16:03:59 UTC  CROP  P23 P23_c01.jpg scan_box=1225,2042,1462,2143 size=700x298
2026-12-02 16:04:00 UTC  CROP  P24 P24_c01.jpg scan_box=983,2142,1120,2230 size=700x450
2026-12-02 16:04:00 UTC  CROP  P25 P25_c01.jpg scan_box=1299,2136,1538,2253 size=700x343
2026-12-02 16:04:00 UTC  CROP  P26 P26_c01.jpg scan_box=1508,2144,1676,2284 size=700x583 on=page.jpg
2026-12-02 16:04:00 UTC  CROP  P27 P27_c01.jpg scan_box=1218,2264,1362,2350 size=700x418
2026-12-02 16:04:00 UTC  CROP  P27 P27_c02.jpg scan_box=1467,2265,1593,2351 size=700x478
2026-12-02 16:04:00 UTC  CROP  P28 P28_c01.jpg scan_box=28,1028,330,1340 size=678x700 on=G04
2026-12-02 16:04:01 UTC  CROP  X01 X01_c01.jpg scan_box=554,1590,799,1680 size=700x257 on=G05
2026-12-02 16:05:33 UTC  READINGS  places=14 letters=21 seen_sha256=d674ba734591793dbfb2e9f37b0ac73f2675f5f7a2dea6057c9deae3e5716fe7
2026-12-02 16:22:37 UTC  CROP  X01 X01_c02.jpg scan_box=1297,1098,1517,1172 size=700x235 on=G04
2026-12-02 16:25:12 UTC  APPLY  places=14 changed=8 page_sha256=6fa2aeb71962543c6eee85bbea6fc38243276c9a3a59b2d80c4195daa6b6d038 answers_sha256=c42b6d31227df7164294825a26329d11b07a37eb0a806fe7da46d18d592134c5 unknown_commands=0
2026-12-02 16:25:12 UTC  DONE  all conditions hold
2026-12-02 16:26:16 UTC  DONE  all conditions hold
```
