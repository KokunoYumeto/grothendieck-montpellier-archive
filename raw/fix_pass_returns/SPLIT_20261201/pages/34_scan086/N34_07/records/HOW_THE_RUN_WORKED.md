# How the run worked: N34_07_34_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_07_34_086

Page: cote 34, scan 86. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:55:29 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=14
2026-12-01 17:56:23 UTC  CROP  P01 P01_c01.jpg scan_box=613,78,713,159 size=700x567
2026-12-01 17:56:23 UTC  CROP  P02 P02_c01.jpg scan_box=1163,112,1429,184 size=700x189
2026-12-01 17:56:23 UTC  CROP  P07 P07_c01.jpg scan_box=614,548,699,633 size=700x700
2026-12-01 17:56:23 UTC  CROP  P09 P09_c01.jpg scan_box=838,705,1220,776 size=700x130
2026-12-01 17:56:24 UTC  CROP  P10 P10_c01.jpg scan_box=1168,712,1512,782 size=700x142
2026-12-01 17:56:24 UTC  CROP  P12 P12_c01.jpg scan_box=244,904,363,944 size=700x235
2026-12-01 17:56:24 UTC  CROP  P13 P13_c01.jpg scan_box=625,939,1001,1058 size=700x222
2026-12-01 17:56:24 UTC  CROP  P13 P13_c02.jpg scan_box=1025,940,1274,1049 size=700x306
2026-12-01 17:56:24 UTC  CROP  P13 P13_c03.jpg scan_box=1294,946,1639,1053 size=700x217
2026-12-01 17:56:25 UTC  CROP  P17 P17_c01.jpg scan_box=245,1278,382,1346 size=700x347
2026-12-01 17:56:25 UTC  CROP  P22 P22_c01.jpg scan_box=498,1795,814,1909 size=700x253
2026-12-01 17:56:25 UTC  CROP  P22 P22_c02.jpg scan_box=955,1779,1264,1885 size=700x240
2026-12-01 17:56:25 UTC  CROP  P22 P22_c03.jpg scan_box=1275,1777,1609,1895 size=700x247
2026-12-01 17:56:25 UTC  CROP  P24 P24_c01.jpg scan_box=273,2101,531,2148 size=700x128
2026-12-01 17:57:01 UTC  READINGS  places=10 letters=18 seen_sha256=f88ea683a64f06d164552ee1c911ec4a5e50c643b15eadd14c6b0f4cf35c00cb
2026-12-01 17:59:11 UTC  APPLY  places=10 changed=6 page_sha256=6ad4b483ffe10e245b9b8b5792bcebd5eceee9db7ada529c1d768b45e9f51866 answers_sha256=5217da57dc7b00c444f0d41317513c3b5699b210940acbe880205e4264b9a57d unknown_commands=0
2026-12-01 17:59:11 UTC  DONE  all conditions hold
2026-12-01 18:25:49 UTC  DONE  all conditions hold
```
