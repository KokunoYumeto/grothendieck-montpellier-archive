# How the run worked: Q158_14_158_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_14_158_080

Page: cote 158, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:35 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=16
2026-12-02 12:54:46 UTC  CROP  P03 P03_c01.jpg scan_box=630,167,721,240 size=700x562
2026-12-02 12:54:46 UTC  CROP  P07 P07_c01.jpg scan_box=260,802,504,973 size=700x491
2026-12-02 12:54:47 UTC  CROP  P07 P07_c02.jpg scan_box=636,1570,1222,1728 size=700x189
2026-12-02 12:54:47 UTC  CROP  P07 P07_c03.jpg scan_box=324,1181,628,1413 size=700x534
2026-12-02 12:54:47 UTC  CROP  P07 P07_c04.jpg scan_box=704,1252,1364,1395 size=700x152
2026-12-02 12:54:48 UTC  CROP  P08 P08_c01.jpg scan_box=889,1754,1067,1912 size=700x621
2026-12-02 12:54:48 UTC  CROP  P08 P08_c02.jpg scan_box=1054,1802,1517,1919 size=700x177
2026-12-02 12:54:49 UTC  CROP  P09 P09_c01.jpg scan_box=1257,1916,1567,2027 size=700x251
2026-12-02 12:54:49 UTC  CROP  P10 P10_c01.jpg scan_box=378,2039,517,2141 size=700x514
2026-12-02 12:54:49 UTC  CROP  P11 P11_c01.jpg scan_box=874,2031,1044,2129 size=700x404
2026-12-02 12:54:49 UTC  CROP  P12 P12_c01.jpg scan_box=1048,2039,1191,2108 size=700x338
2026-12-02 12:56:02 UTC  CROP  P07 P07_c05.jpg scan_box=1161,1538,1625,1702 size=700x247 on=page.jpg
2026-12-02 12:56:03 UTC  CROP  P09 P09_c02.jpg scan_box=1355,1931,1458,2004 size=700x496
2026-12-02 12:57:06 UTC  READINGS  places=11 letters=22 seen_sha256=25153f6193466645d778878ca582a0edf0fc8dfe1a479b6c032062a3245745a1
2026-12-02 12:59:05 UTC  APPLY  places=11 changed=5 page_sha256=d94790246a698b913b951712e0080481c4611f106ab066836180486efd9ce44a answers_sha256=50f86c904e646ec222b45b652ddd415f686491373eb0f5a5a1360f085ef4aa9e unknown_commands=0
2026-12-02 12:59:05 UTC  DONE  all conditions hold
2026-12-02 13:15:44 UTC  DONE  all conditions hold
```
