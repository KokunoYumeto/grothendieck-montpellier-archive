# How the run worked: Q133_03_133_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_03_133_025

Page: cote 133, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:39 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=15
2026-12-02 13:02:25 UTC  CROP  P02 P02_c01.jpg scan_box=922,323,1224,429 size=700x246
2026-12-02 13:02:25 UTC  CROP  P03 P03_c01.jpg scan_box=822,400,1142,505 size=700x230
2026-12-02 13:02:26 UTC  CROP  P04 P04_c01.jpg scan_box=1149,428,1406,511 size=700x226
2026-12-02 13:02:26 UTC  CROP  P06 P06_c01.jpg scan_box=745,616,1149,710 size=700x163
2026-12-02 13:02:26 UTC  CROP  P08 P08_c01.jpg scan_box=1249,919,1379,1056 size=664x700
2026-12-02 13:02:26 UTC  CROP  P09 P09_c01.jpg scan_box=417,1043,1068,1183 size=700x151
2026-12-02 13:02:27 UTC  CROP  P10 P10_c01.jpg scan_box=1081,1180,1426,1296 size=700x235
2026-12-02 13:02:27 UTC  CROP  P11 P11_c01.jpg scan_box=523,1408,751,1527 size=700x365
2026-12-02 13:02:27 UTC  CROP  P12 P12_c01.jpg scan_box=862,1366,1106,1478 size=700x321
2026-12-02 13:02:27 UTC  CROP  P13 P13_c01.jpg scan_box=923,1371,1290,1488 size=700x223
2026-12-02 13:02:28 UTC  CROP  P14 P14_c01.jpg scan_box=360,1641,733,1743 size=700x191
2026-12-02 13:02:28 UTC  CROP  P15 P15_c01.jpg scan_box=785,1620,1160,1737 size=700x218
2026-12-02 13:03:28 UTC  READINGS  places=12 letters=23 seen_sha256=bfc45565b53dda846a9278b5687022d26f6e28b3b83e1a5c488b8d5cdf1a2e75
2026-12-02 13:05:15 UTC  CROP  X01 X01_c01.jpg scan_box=1384,1624,1610,1714 size=700x279 on=G04
2026-12-02 13:05:16 UTC  CROP  X02 X02_c01.jpg scan_box=280,339,867,431 size=700x110 on=G01
2026-12-02 13:06:34 UTC  APPLY  places=12 changed=11 page_sha256=ae785da2808309d7fd1519218f1419538cc0e6741022aeea8a96f0c94a277090 answers_sha256=bba1601a53eaa1f3fdde26ef9bd3e485891b6bb16ee724d9e6519f048940accb unknown_commands=0
2026-12-02 13:06:35 UTC  DONE  all conditions hold
2026-12-02 13:22:23 UTC  DONE  all conditions hold
2026-12-02 13:23:54 UTC  APPLY  places=12 changed=11 page_sha256=ae785da2808309d7fd1519218f1419538cc0e6741022aeea8a96f0c94a277090 answers_sha256=a9e96db3a09c236f18fec5285d058e8cc71180b299e7b5bf9f7856feac36bb52 unknown_commands=0
2026-12-02 13:23:54 UTC  DONE  all conditions hold
2026-12-02 13:26:18 UTC  DONE  all conditions hold
```
