# How the run worked: Q93_35_93_226

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_35_93_226

Page: cote 93, scan 226. Written by tools/done.py from out/progress.log, 2026-12-02 19:15:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 18:48:28 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=15
2026-12-02 18:49:27 UTC  CROP  P01 P01_c01.jpg scan_box=1045,198,1240,273 size=700x269
2026-12-02 18:49:27 UTC  CROP  P02 P02_c01.jpg scan_box=1034,543,1142,624 size=700x525
2026-12-02 18:49:28 UTC  CROP  P03 P03_c01.jpg scan_box=1429,689,1648,764 size=700x240
2026-12-02 18:49:28 UTC  CROP  P04 P04_c01.jpg scan_box=818,713,1024,786 size=700x248
2026-12-02 18:49:29 UTC  CROP  P05 P05_c01.jpg scan_box=514,1127,700,1204 size=700x290
2026-12-02 18:49:29 UTC  CROP  P06 P06_c01.jpg scan_box=907,1118,1020,1178 size=700x372
2026-12-02 18:49:30 UTC  CROP  P08 P08_c01.jpg scan_box=314,1362,461,1447 size=700x405
2026-12-02 18:49:31 UTC  CROP  P09 P09_c01.jpg scan_box=1028,1515,1403,1589 size=700x138
2026-12-02 18:49:31 UTC  CROP  P10 P10_c01.jpg scan_box=845,1572,1070,1644 size=700x224
2026-12-02 18:49:32 UTC  CROP  P11 P11_c01.jpg scan_box=894,1647,1053,1706 size=700x260
2026-12-02 18:49:32 UTC  CROP  P14 P14_c01.jpg scan_box=465,2035,544,2110 size=700x665
2026-12-02 18:50:27 UTC  READINGS  places=11 letters=22 seen_sha256=38cf220de505acd59a5b8aaeb0c1b5da32b71dc5582f6afd275ba5d01437525e
2026-12-02 18:51:59 UTC  APPLY  places=11 changed=2 page_sha256=1b166895dafb9b1a23a71d2cf4544edb548dd61fce960ebff63a2ba339012bcd answers_sha256=ba5d883aadc56e2949a7746612251acfa6b64cdd2faa7863cfd35d1531d9f440 unknown_commands=0
2026-12-02 18:51:59 UTC  DONE  all conditions hold
2026-12-02 19:15:10 UTC  DONE  all conditions hold
```
