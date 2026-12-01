# How the run worked: N34_14_34_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_14_34_164

Page: cote 34, scan 164. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:56:17 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=10
2026-12-01 17:57:00 UTC  CROP  P06 P06_c01.jpg scan_box=979,433,1230,491 size=700x162
2026-12-01 17:57:00 UTC  CROP  P08 P08_c01.jpg scan_box=248,555,361,631 size=700x471
2026-12-01 17:57:00 UTC  CROP  P09 P09_c01.jpg scan_box=485,544,731,635 size=700x259
2026-12-01 17:57:01 UTC  CROP  P15 P15_c01.jpg scan_box=647,988,934,1077 size=700x217
2026-12-01 17:57:01 UTC  CROP  P20 P20_c01.jpg scan_box=1082,1320,1493,1378 size=700x99
2026-12-01 17:57:01 UTC  CROP  P22 P22_c01.jpg scan_box=1098,1414,1543,1488 size=700x116
2026-12-01 17:57:02 UTC  CROP  P27 P27_c01.jpg scan_box=1223,1648,1522,1730 size=700x192
2026-12-01 17:57:56 UTC  CROP  P02 P02_c01.jpg scan_box=1374,72,1580,194 size=700x415 on=page.jpg
2026-12-01 17:57:57 UTC  CROP  P31 P31_c01.jpg scan_box=15,1242,198,1719 size=269x700
2026-12-01 17:57:59 UTC  CROP  P31 P31_c02.jpg scan_box=15,1649,206,2073 size=315x700
2026-12-01 17:58:37 UTC  CROP  P08 P08_c02.jpg scan_box=565,479,706,550 size=700x352
2026-12-01 17:58:39 UTC  CROP  P27 P27_c02.jpg scan_box=1322,1755,1541,1835 size=700x256
2026-12-01 17:59:09 UTC  READINGS  places=9 letters=17 seen_sha256=fffcca892b467f6f7d1ba29ff8d5c535a01ee071cec4ea9eee16e7ae7fc24428
2026-12-01 18:00:57 UTC  APPLY  places=9 changed=4 page_sha256=00b138a60bc85af09041132d6b964f9b406c5d4371b5e09a38534a5d751ba0eb answers_sha256=dff8ee3879c1c8ef6f252ad691936dd85b3907ecf06db7739908b35ff5c8a084 unknown_commands=0
2026-12-01 18:00:57 UTC  DONE  all conditions hold
2026-12-01 18:06:58 UTC  APPLY  places=9 changed=4 page_sha256=00b138a60bc85af09041132d6b964f9b406c5d4371b5e09a38534a5d751ba0eb answers_sha256=e428a95ff2dfd070d2d1d8c4720cbd47fa0cb29411cafa3f5cd6dc027d32636e unknown_commands=0
2026-12-01 18:06:58 UTC  DONE  all conditions hold
2026-12-01 18:08:25 UTC  DONE  all conditions hold
```
