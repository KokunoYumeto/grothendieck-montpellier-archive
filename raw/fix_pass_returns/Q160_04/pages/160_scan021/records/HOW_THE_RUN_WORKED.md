# How the run worked: Q160_04_160_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_04_160_021

Page: cote 160, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:27:10 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=6
2026-12-02 13:28:45 UTC  CROP  P01 P01_c01.jpg scan_box=204,42,622,184 size=700x238
2026-12-02 13:28:45 UTC  CROP  P01 P01_c02.jpg scan_box=653,31,1062,187 size=700x267
2026-12-02 13:28:46 UTC  CROP  P01 P01_c03.jpg scan_box=1054,32,1335,212 size=700x448 on=page.jpg
2026-12-02 13:28:46 UTC  CROP  P01 P01_c04.jpg scan_box=1299,28,1640,228 size=700x411 on=page.jpg
2026-12-02 13:28:47 UTC  CROP  P02 P02_c01.jpg scan_box=250,307,557,663 size=604x700
2026-12-02 13:28:47 UTC  CROP  P02 P02_c02.jpg scan_box=549,478,922,657 size=700x336
2026-12-02 13:28:47 UTC  CROP  P03 P03_c01.jpg scan_box=393,688,812,1014 size=700x545
2026-12-02 13:28:48 UTC  CROP  P03 P03_c02.jpg scan_box=998,624,1584,856 size=700x277 on=page.jpg
2026-12-02 13:28:48 UTC  CROP  P04 P04_c01.jpg scan_box=196,1084,481,1178 size=700x231
2026-12-02 13:28:49 UTC  CROP  P04 P04_c02.jpg scan_box=429,1195,704,1403 size=700x529
2026-12-02 13:28:49 UTC  CROP  P05 P05_c01.jpg scan_box=229,1430,552,1683 size=700x548
2026-12-02 13:28:50 UTC  CROP  P05 P05_c02.jpg scan_box=519,1474,1101,1604 size=700x156
2026-12-02 13:28:50 UTC  CROP  P06 P06_c01.jpg scan_box=594,1702,1007,1846 size=700x244
2026-12-02 13:28:51 UTC  CROP  P06 P06_c02.jpg scan_box=586,1864,1008,2111 size=700x410
2026-12-02 13:28:51 UTC  CROP  P06 P06_c03.jpg scan_box=926,2024,1319,2345 size=700x572 on=page.jpg
2026-12-02 13:29:50 UTC  READINGS  places=8 letters=16 seen_sha256=f1d46728537578a1a4f0387455d44eac17018a2309cbce1ef176d37d473c6f60
2026-12-02 13:31:40 UTC  APPLY  places=8 changed=6 page_sha256=38d509e272755049f05a4e6a978fb74f668e1120a23a3ded1fb121098d779e38 answers_sha256=a8e43102a83de2a1e683f54bc3173a77a0d90b41ec989c289620c747c43ebdb6 unknown_commands=0
2026-12-02 13:31:40 UTC  DONE  all conditions hold
2026-12-02 13:41:33 UTC  DONE  all conditions hold
```
