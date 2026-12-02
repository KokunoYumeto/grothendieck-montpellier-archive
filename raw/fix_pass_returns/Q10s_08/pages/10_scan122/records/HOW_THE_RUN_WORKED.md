# How the run worked: Q10s_08_10_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_08_10_122

Page: cote 10, scan 122. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:31 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=30
2026-12-02 15:52:03 UTC  CROP  P03 P03_c01.jpg scan_box=1579,332,1662,407 size=700x633
2026-12-02 15:52:03 UTC  CROP  P04 P04_c01.jpg scan_box=1439,419,1549,489 size=700x445
2026-12-02 15:52:04 UTC  CROP  P09 P09_c01.jpg scan_box=1383,781,1445,836 size=700x621
2026-12-02 15:52:04 UTC  CROP  P10 P10_c01.jpg scan_box=251,854,381,909 size=700x296
2026-12-02 15:52:04 UTC  CROP  P14 P14_c01.jpg scan_box=547,916,604,971 size=700x675
2026-12-02 15:52:04 UTC  CROP  P16 P16_c01.jpg scan_box=1253,1059,1306,1114 size=675x700
2026-12-02 15:52:04 UTC  CROP  P17 P17_c01.jpg scan_box=1511,1134,1578,1192 size=700x606
2026-12-02 15:52:04 UTC  CROP  P18 P18_c01.jpg scan_box=1486,1207,1549,1263 size=700x622
2026-12-02 15:52:04 UTC  CROP  P19 P19_c01.jpg scan_box=770,1277,865,1335 size=700x427
2026-12-02 15:52:05 UTC  CROP  P24 P24_c01.jpg scan_box=1515,1496,1571,1547 size=700x638
2026-12-02 15:52:05 UTC  CROP  P27 P27_c01.jpg scan_box=1572,1763,1643,1829 size=700x651
2026-12-02 15:52:05 UTC  CROP  P30 P30_c01.jpg scan_box=1051,1969,1209,2064 size=700x421
2026-12-02 15:52:05 UTC  CROP  P33 P33_c01.jpg scan_box=11,1197,289,1536 size=574x700 on=page.jpg
2026-12-02 15:52:05 UTC  CROP  P34 P34_c01.jpg scan_box=19,1468,273,1658 size=700x524 on=G05
2026-12-02 15:52:05 UTC  CROP  P36 P36_c01.jpg scan_box=11,1060,267,1277 size=700x593 on=page.jpg
2026-12-02 15:53:25 UTC  CROP  P07 P07_c01.jpg scan_box=1092,568,1399,632 size=700x146 on=G02
2026-12-02 15:53:25 UTC  CROP  P34 P34_c02.jpg scan_box=1,1344,286,1543 size=700x489 on=G05
2026-12-02 15:53:25 UTC  CROP  P36 P36_c02.jpg scan_box=6,1510,263,1653 size=700x389 on=G05
2026-12-02 15:54:02 UTC  READINGS  places=15 letters=19 seen_sha256=92fb09490cfd3cbc661c3162b378e1fe2caa2ac1169bd561e9c904e1f19488dc
2026-12-02 15:57:27 UTC  APPLY  places=15 changed=7 page_sha256=b7b695941f40f426f40a8ae6091946c167cd49af31d98fdb9b8097b60313c788 answers_sha256=58135fa7d486c3757cb5db6337e939c0e38684494d994c24cf385b75e6ac1398 unknown_commands=0
2026-12-02 15:57:27 UTC  DONE  all conditions hold
```
