# How the run worked: Q156x6_08_156-6_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_08_156-6_071

Page: cote 156-6, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: P18 (none (G05 x0.78)), P24 (none (G05 x0.78)).

## The log

```
2026-12-03 11:55:07 UTC  PLACES  places=18 pictures=5 his=8 placed_by_map=26
2026-12-03 11:55:48 UTC  CROP  P01 P01_c01.jpg scan_box=759,78,1031,191 size=700x291
2026-12-03 11:55:48 UTC  CROP  P03 P03_c01.jpg scan_box=1357,97,1484,157 size=700x331
2026-12-03 11:55:49 UTC  CROP  P04 P04_c01.jpg scan_box=1296,272,1440,353 size=700x394
2026-12-03 11:55:49 UTC  CROP  P05 P05_c01.jpg scan_box=896,476,1011,580 size=700x633
2026-12-03 11:55:49 UTC  CROP  P06 P06_c01.jpg scan_box=1014,474,1127,557 size=700x514
2026-12-03 11:55:49 UTC  CROP  P07 P07_c01.jpg scan_box=1129,507,1256,565 size=700x320
2026-12-03 11:55:49 UTC  CROP  P08 P08_c01.jpg scan_box=420,628,532,721 size=700x581
2026-12-03 11:55:49 UTC  CROP  P10 P10_c01.jpg scan_box=1391,799,1662,914 size=700x297
2026-12-03 11:55:50 UTC  CROP  P14 P14_c01.jpg scan_box=544,1167,933,1281 size=700x205
2026-12-03 11:55:50 UTC  CROP  P14 P14_c02.jpg scan_box=939,1165,1362,1258 size=700x154
2026-12-03 11:55:50 UTC  CROP  P15 P15_c01.jpg scan_box=250,1303,636,1431 size=700x232
2026-12-03 11:55:50 UTC  CROP  P16 P16_c01.jpg scan_box=1003,1409,1546,1522 size=700x146
2026-12-03 11:55:50 UTC  CROP  P16 P16_c02.jpg scan_box=716,1507,1408,1582 size=700x76
2026-12-03 11:55:50 UTC  CROP  P17 P17_c01.jpg scan_box=1005,1575,1216,1632 size=700x189
2026-12-03 11:55:50 UTC  CROP  P20 P20_c01.jpg scan_box=429,1810,807,1940 size=700x241
2026-12-03 11:55:50 UTC  CROP  P23 P23_c01.jpg scan_box=1593,1911,1665,2005 size=536x700
2026-12-03 11:55:51 UTC  CROP  P25 P25_c01.jpg scan_box=242,2167,451,2232 size=700x218
2026-12-03 11:55:51 UTC  CROP  P26 P26_c01.jpg scan_box=387,2227,570,2308 size=700x310
2026-12-03 11:55:51 UTC  CROP  P26 P26_c02.jpg scan_box=1222,2195,1608,2276 size=700x147
2026-12-03 11:56:34 UTC  READINGS  places=18 letters=29 seen_sha256=bbe4216295913690bca02df3f58cf41016c70acf8ce7cd1b9b6f5b80bdd5629e
2026-12-03 11:57:23 UTC  CROP  X01 X01_c01.jpg scan_box=508,393,662,502 size=700x495 on=G02
2026-12-03 11:58:22 UTC  APPLY  places=18 changed=15 page_sha256=ba2c2482c63c7b7e1e6b2e1a002188c910936988a19bb794668ef9640b7ec771 answers_sha256=b76f00ba12d519b332a1312d0063aa6eca19ded5b691aa3abe9398c5ae419104 unknown_commands=0
2026-12-03 11:58:23 UTC  DONE  all conditions hold
2026-12-03 12:14:05 UTC  DONE  all conditions hold
```
