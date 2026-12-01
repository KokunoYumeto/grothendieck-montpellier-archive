# How the run worked: N34_12_34_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_12_34_143

Page: cote 34, scan 143. Written by tools/done.py from out/progress.log, 2026-12-01 18:10:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:46:23 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=6
2026-12-01 17:46:48 UTC  CROP  P01 P01_c01.jpg scan_box=250,54,337,121 size=700x539
2026-12-01 17:46:48 UTC  CROP  P03 P03_c01.jpg scan_box=1424,133,1561,225 size=700x470
2026-12-01 17:46:48 UTC  CROP  P03 P03_c02.jpg scan_box=1520,141,1629,231 size=700x578
2026-12-01 17:46:49 UTC  CROP  P04 P04_c01.jpg scan_box=273,401,534,484 size=700x223
2026-12-01 17:46:49 UTC  CROP  P05 P05_c01.jpg scan_box=267,482,907,571 size=700x97
2026-12-01 17:46:49 UTC  CROP  P21 P21_c01.jpg scan_box=302,1418,588,1501 size=700x203
2026-12-01 17:46:49 UTC  CROP  P24 P24_c01.jpg scan_box=479,1929,539,1997 size=618x700
2026-12-01 17:47:19 UTC  READINGS  places=6 letters=10 seen_sha256=b115384912137ef6fe810591e432d8ae45fbc32db93a764f726b519c2f0ba063
2026-12-01 17:47:41 UTC  CROP  P04 P04_c02.jpg scan_box=390,402,534,463 size=700x297
2026-12-01 17:48:20 UTC  APPLY  places=6 changed=3 page_sha256=50ba6324ceebe7fd2e5d33a856c819cd77ae9da8168872dce09bf7605fbb41e4 answers_sha256=dd21b6bc1a3cea153aeed939a7a2b487b1f1ff501b26ff8e367e616db0e42f83 unknown_commands=0
2026-12-01 17:48:21 UTC  DONE  all conditions hold
2026-12-01 18:10:08 UTC  DONE  all conditions hold
```
