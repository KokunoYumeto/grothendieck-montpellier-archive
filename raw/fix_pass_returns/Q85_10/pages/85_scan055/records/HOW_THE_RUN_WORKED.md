# How the run worked: Q85_10_85_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_10_85_055

Page: cote 85, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:02 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=18
2026-12-02 12:02:17 UTC  CROP  P02 P02_c01.jpg scan_box=897,310,1451,393 size=700x105
2026-12-02 12:02:17 UTC  CROP  P04 P04_c01.jpg scan_box=826,859,937,929 size=700x441
2026-12-02 12:02:17 UTC  CROP  P05 P05_c01.jpg scan_box=491,1169,580,1255 size=700x676
2026-12-02 12:02:17 UTC  CROP  P09 P09_c01.jpg scan_box=377,1354,691,1466 size=700x250
2026-12-02 12:02:18 UTC  CROP  P10 P10_c01.jpg scan_box=842,1359,1039,1456 size=700x345
2026-12-02 12:02:18 UTC  CROP  P11 P11_c01.jpg scan_box=613,1463,909,1546 size=700x196
2026-12-02 12:02:18 UTC  CROP  P13 P13_c01.jpg scan_box=1317,1450,1444,1551 size=700x557
2026-12-02 12:02:18 UTC  CROP  P17 P17_c01.jpg scan_box=746,1869,1021,1936 size=700x171
2026-12-02 12:02:18 UTC  CROP  P18 P18_c01.jpg scan_box=407,2278,514,2339 size=700x399
2026-12-02 12:02:19 UTC  CROP  P15 P15_c01.jpg scan_box=1359,1568,1503,1679 size=700x540
2026-12-02 12:02:19 UTC  CROP  P16 P16_c01.jpg scan_box=1156,1673,1389,1765 size=700x276
2026-12-02 12:03:10 UTC  CROP  P17 P17_c02.jpg scan_box=450,1928,731,2021 size=700x232
2026-12-02 12:03:11 UTC  CROP  P09 P09_c02.jpg scan_box=606,1341,764,1454 size=700x501
2026-12-02 12:03:45 UTC  READINGS  places=9 letters=16 seen_sha256=f83865bef94f34cc6c57f2a12d806ec089d9647e84dd2e2cc983ce000a7aba4a
2026-12-02 12:05:33 UTC  APPLY  places=9 changed=7 page_sha256=0bef31157ca55cb3a2f01ded33fd2ef386b1aa53705653a03ad8e2b4c006c40a answers_sha256=2734706990c5d34f4dda014f599ffdc46ef79f5b89085d42eed6135229020132 unknown_commands=0
2026-12-02 12:05:33 UTC  DONE  all conditions hold
2026-12-02 12:12:27 UTC  DONE  all conditions hold
```
