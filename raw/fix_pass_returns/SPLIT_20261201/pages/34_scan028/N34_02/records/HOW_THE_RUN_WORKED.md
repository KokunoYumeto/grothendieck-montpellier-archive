# How the run worked: N34_02_34_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_02_34_028

Page: cote 34, scan 28. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:51:23 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=9
2026-12-01 17:51:58 UTC  CROP  P05 P05_c01.jpg scan_box=585,568,897,755 size=700x420
2026-12-01 17:51:58 UTC  CROP  P05 P05_c02.jpg scan_box=898,562,1153,677 size=700x316
2026-12-01 17:51:59 UTC  CROP  P06 P06_c01.jpg scan_box=822,763,1183,836 size=700x142
2026-12-01 17:51:59 UTC  CROP  P06 P06_c02.jpg scan_box=652,814,1044,905 size=700x162
2026-12-01 17:52:00 UTC  CROP  P07 P07_c01.jpg scan_box=1332,803,1603,877 size=700x191
2026-12-01 17:52:00 UTC  CROP  P08 P08_c01.jpg scan_box=1299,729,1659,851 size=700x237
2026-12-01 17:52:01 UTC  CROP  P10 P10_c01.jpg scan_box=635,999,744,1091 size=700x591
2026-12-01 17:52:01 UTC  CROP  P11 P11_c01.jpg scan_box=541,1076,828,1184 size=700x263
2026-12-01 17:52:01 UTC  CROP  P11 P11_c02.jpg scan_box=836,1067,1115,1158 size=700x228
2026-12-01 17:52:02 UTC  CROP  P20 P20_c01.jpg scan_box=666,1775,768,1840 size=700x446
2026-12-01 17:52:02 UTC  CROP  P24 P24_c01.jpg scan_box=693,1960,1165,2045 size=700x126
2026-12-01 17:52:03 UTC  CROP  P24 P24_c02.jpg scan_box=704,2043,1117,2114 size=700x120
2026-12-01 17:52:03 UTC  CROP  P24 P24_c03.jpg scan_box=1196,1941,1607,2108 size=700x284
2026-12-01 17:52:53 UTC  READINGS  places=8 letters=16 seen_sha256=0c9ce0bfaaed5a13611ba2027d29ba11c1b4dd8d9c580c4167487796a69134cd
2026-12-01 17:54:19 UTC  APPLY  places=8 changed=1 page_sha256=4dd46ffd81f47530c25082b75568255e14d27544aad1f70d5a01b562dbfd8445 answers_sha256=37f7a1e6926b8e1bf319af23215455b8a2115e68482a0c18bc505bff14dbb8ac unknown_commands=0
2026-12-01 17:54:19 UTC  DONE  all conditions hold
2026-12-01 18:05:25 UTC  DONE  all conditions hold
```
