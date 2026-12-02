# How the run worked: Q10s_12_10_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_12_10_165

Page: cote 10, scan 165. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 1 |
| SENSE | 5 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: P04 (none (G02 x0.95)), P14 (none (G03 x1.00)).

## The log

```
2026-12-02 15:43:16 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=19
2026-12-02 15:44:57 UTC  CROP  P01 P01_c01.jpg scan_box=1092,48,1554,160 size=700x170
2026-12-02 15:44:57 UTC  CROP  P05 P05_c01.jpg scan_box=1281,256,1382,321 size=700x450
2026-12-02 15:44:58 UTC  CROP  P06 P06_c01.jpg scan_box=803,341,938,408 size=700x347
2026-12-02 15:44:58 UTC  CROP  P07 P07_c01.jpg scan_box=1425,327,1547,404 size=700x442
2026-12-02 15:44:58 UTC  CROP  P08 P08_c01.jpg scan_box=936,435,1050,501 size=700x405
2026-12-02 15:44:58 UTC  CROP  P09 P09_c01.jpg scan_box=1033,473,1466,600 size=700x205
2026-12-02 15:44:58 UTC  CROP  P11 P11_c01.jpg scan_box=1128,589,1537,714 size=700x214
2026-12-02 15:44:58 UTC  CROP  X01 X01_c01.jpg scan_box=941,721,1673,822 size=700x97 on=G03
2026-12-02 15:44:59 UTC  CROP  P13 P13_c01.jpg scan_box=418,846,803,932 size=700x156
2026-12-02 15:44:59 UTC  CROP  P15 P15_c01.jpg scan_box=581,932,892,1042 size=700x248
2026-12-02 15:44:59 UTC  CROP  P17 P17_c01.jpg scan_box=972,1466,1223,1538 size=700x201
2026-12-02 15:44:59 UTC  CROP  P18 P18_c01.jpg scan_box=1126,1635,1476,1726 size=700x182
2026-12-02 15:44:59 UTC  CROP  P19 P19_c01.jpg scan_box=483,1751,666,1840 size=700x340
2026-12-02 15:45:00 UTC  CROP  P20 P20_c01.jpg scan_box=157,1203,601,1567 size=700x574 on=G04
2026-12-02 15:45:00 UTC  CROP  P02 P02_c01.jpg scan_box=758,132,873,216 size=700x511
2026-12-02 15:45:00 UTC  CROP  P10 P10_c01.jpg scan_box=610,625,834,747 size=700x381
2026-12-02 15:46:20 UTC  CROP  X01 X01_c02.jpg scan_box=1124,735,1280,807 size=700x323 on=G03
2026-12-02 15:46:20 UTC  CROP  X01 X01_c03.jpg scan_box=1368,703,1577,791 size=700x295 on=G03
2026-12-02 15:46:20 UTC  CROP  P20 P20_c02.jpg scan_box=84,1297,363,1484 size=700x469 on=page.jpg
2026-12-02 15:47:06 UTC  READINGS  places=16 letters=17 seen_sha256=f76ba0220111679bcc1a34b2a5d99f03727ffeab9085f241e4b804b690b7b53e
2026-12-02 15:48:57 UTC  CROP  P11 P11_c02.jpg scan_box=1274,614,1369,684 size=700x516
2026-12-02 15:50:15 UTC  APPLY  places=16 changed=12 page_sha256=6c0a7e4ecc82606d4b61a4da20ec29f3cec4b0c853232e23c45be5832b310333 answers_sha256=32d65e9ab15ce526b8c5bc2bedf53124200e29ac46b9a8e1ac3f2cff1e6e846a unknown_commands=0
2026-12-02 15:50:16 UTC  DONE  all conditions hold
```
