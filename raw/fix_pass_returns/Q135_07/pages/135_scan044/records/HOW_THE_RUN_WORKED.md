# How the run worked: Q135_07_135_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_07_135_044

Page: cote 135, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:27 UTC  PLACES  places=11 pictures=11 his=0 placed_by_map=29
2026-12-02 11:54:19 UTC  CROP  P10 P10_c01.jpg scan_box=1113,776,1189,845 size=700x636
2026-12-02 11:54:19 UTC  CROP  P11 P11_c01.jpg scan_box=1291,759,1359,844 size=560x700
2026-12-02 11:54:19 UTC  CROP  P21 P21_c01.jpg scan_box=408,1519,604,1590 size=700x254
2026-12-02 11:54:20 UTC  CROP  P22 P22_c01.jpg scan_box=627,1519,862,1592 size=700x217
2026-12-02 11:54:20 UTC  CROP  P29 P29_c01.jpg scan_box=524,2185,926,2253 size=700x118
2026-12-02 11:54:20 UTC  CROP  P03 P03_c01.jpg scan_box=479,342,649,385 size=700x177 on=G02
2026-12-02 11:54:20 UTC  CROP  P05 P05_c01.jpg scan_box=840,446,975,515 size=700x358
2026-12-02 11:54:20 UTC  CROP  P09 P09_c01.jpg scan_box=1348,729,1409,777 size=700x551
2026-12-02 11:54:21 UTC  CROP  P12 P12_c01.jpg scan_box=780,878,1368,950 size=700x86
2026-12-02 11:54:21 UTC  CROP  P15 P15_c01.jpg scan_box=1212,1045,1279,1101 size=700x585
2026-12-02 11:54:21 UTC  CROP  P18 P18_c01.jpg scan_box=903,1305,1057,1359 size=700x245
2026-12-02 11:54:21 UTC  CROP  P20 P20_c01.jpg scan_box=1301,1470,1455,1519 size=700x223
2026-12-02 11:55:39 UTC  READINGS  places=11 letters=21 seen_sha256=527f00e1e6c4a23562bb256f14e5a885bdd2b1c1ea8cff01643cda7d85ee4859
2026-12-02 11:57:45 UTC  APPLY  places=11 changed=6 page_sha256=0e584b205327e1ff23243c2487eede04ec19d62e4a085d765f35ae90f87dfc51 answers_sha256=c89226edcb3e394ceb63100a8f54a041dd2c9b6e2a44254cbc3f760172ee46df unknown_commands=0
2026-12-02 11:57:45 UTC  DONE  all conditions hold
2026-12-02 12:14:19 UTC  DONE  all conditions hold
2026-12-02 12:15:20 UTC  DONE  all conditions hold
```
