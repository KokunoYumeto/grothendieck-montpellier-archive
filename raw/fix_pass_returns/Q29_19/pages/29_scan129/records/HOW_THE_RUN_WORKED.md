# How the run worked: Q29_19_29_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_19_29_129

Page: cote 29, scan 129. Written by tools/done.py from out/progress.log, 2026-12-03 14:52:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:46:45 UTC  PLACES  places=15 pictures=8 his=0 placed_by_map=26
2026-12-03 14:47:26 UTC  CROP  P01 P01_c01.jpg scan_box=1053,222,1271,283 size=700x196
2026-12-03 14:47:26 UTC  CROP  P02 P02_c01.jpg scan_box=487,276,798,336 size=700x135
2026-12-03 14:47:27 UTC  CROP  P03 P03_c01.jpg scan_box=488,377,721,431 size=700x162
2026-12-03 14:47:27 UTC  CROP  P05 P05_c01.jpg scan_box=355,440,524,503 size=700x261
2026-12-03 14:47:27 UTC  CROP  P06 P06_c01.jpg scan_box=1005,408,1129,468 size=700x339
2026-12-03 14:47:28 UTC  CROP  P07 P07_c01.jpg scan_box=919,486,1065,551 size=700x312
2026-12-03 14:47:28 UTC  CROP  P08 P08_c01.jpg scan_box=354,545,474,598 size=700x309
2026-12-03 14:47:29 UTC  CROP  P10 P10_c01.jpg scan_box=303,754,987,864 size=700x113
2026-12-03 14:47:29 UTC  CROP  P20 P20_c01.jpg scan_box=514,1814,618,1872 size=700x390
2026-12-03 14:47:30 UTC  CROP  P21 P21_c01.jpg scan_box=1340,1870,1458,1928 size=700x344
2026-12-03 14:47:30 UTC  CROP  P22 P22_c01.jpg scan_box=1577,1859,1664,1925 size=700x531
2026-12-03 14:47:30 UTC  CROP  P23 P23_c01.jpg scan_box=810,1927,1030,1993 size=700x210
2026-12-03 14:47:31 UTC  CROP  P24 P24_c01.jpg scan_box=527,1993,649,2085 size=700x528
2026-12-03 14:47:31 UTC  CROP  P25 P25_c01.jpg scan_box=970,2003,1181,2070 size=700x222
2026-12-03 14:47:32 UTC  CROP  P26 P26_c01.jpg scan_box=1195,2014,1286,2072 size=700x446
2026-12-03 14:48:31 UTC  READINGS  places=15 letters=29 seen_sha256=d13881127db71231d4d47e2cbfcbe262e4ce25c32ea664d84c768fb6f9ee2de5
2026-12-03 14:52:38 UTC  APPLY  places=15 changed=6 page_sha256=1b9db731c1fba31acd0f556b61905c2258da12e5794f98f3b9518b77e302d410 answers_sha256=035972d16e137b1cff734f1b4b97965fe8f90cb19e5c1815b346ff39a75cc58a unknown_commands=0
2026-12-03 14:52:38 UTC  DONE  all conditions hold
```
