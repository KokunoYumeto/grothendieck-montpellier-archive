# How the run worked: Q158_12_158_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_12_158_070

Page: cote 158, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:23 UTC  PLACES  places=11 pictures=1 his=0 placed_by_map=10
2026-12-02 09:08:14 UTC  CROP  P01 P01_c01.jpg scan_box=1014,1212,1438,1712 size=594x700 on=page.jpg
2026-12-02 09:08:14 UTC  CROP  P01 P01_c02.jpg scan_box=1014,1436,1418,1676 size=700x416 on=page.jpg
2026-12-02 09:08:14 UTC  CROP  P02 P02_c01.jpg scan_box=427,1360,835,1724 size=700x625 on=page.jpg
2026-12-02 09:08:14 UTC  CROP  P02 P02_c02.jpg scan_box=447,1580,695,1728 size=700x418 on=page.jpg
2026-12-02 09:08:14 UTC  CROP  P03 P03_c01.jpg scan_box=715,1224,931,1340 size=700x376 on=page.jpg
2026-12-02 09:08:14 UTC  CROP  P04 P04_c01.jpg scan_box=287,1100,675,1216 size=700x209 on=page.jpg
2026-12-02 09:08:15 UTC  CROP  P05 P05_c01.jpg scan_box=1078,824,1350,1120 size=643x700 on=page.jpg
2026-12-02 09:08:15 UTC  CROP  P06 P06_c01.jpg scan_box=1314,620,1450,732 size=700x576 on=page.jpg
2026-12-02 09:08:15 UTC  CROP  P07 P07_c01.jpg scan_box=1054,572,1346,788 size=700x518 on=page.jpg
2026-12-02 09:08:15 UTC  CROP  P08 P08_c01.jpg scan_box=631,624,887,768 size=700x394 on=page.jpg
2026-12-02 09:08:15 UTC  CROP  P08 P08_c02.jpg scan_box=67,616,555,768 size=700x218 on=page.jpg
2026-12-02 09:08:15 UTC  CROP  P09 P09_c01.jpg scan_box=659,492,931,620 size=700x329 on=page.jpg
2026-12-02 09:08:16 UTC  CROP  P10 P10_c01.jpg scan_box=938,388,1318,500 size=700x206 on=page.jpg
2026-12-02 09:08:16 UTC  CROP  P11 P11_c01.jpg scan_box=23,2244,156,2340 size=700x505 on=page.jpg
2026-12-02 09:09:13 UTC  CROP  P01 P01_c03.jpg scan_box=1078,1256,1382,1484 size=700x525 on=page.jpg
2026-12-02 09:09:13 UTC  CROP  P02 P02_c03.jpg scan_box=435,1388,831,1628 size=700x424 on=page.jpg
2026-12-02 09:09:51 UTC  READINGS  places=11 letters=22 seen_sha256=afbcae837496573429b3c05ef12e325e56510920a9f222e3bb254387354d422c
2026-12-02 09:11:00 UTC  CROP  P11 P11_c02.jpg scan_box=23,1096,699,1236 size=700x145 on=page.jpg
2026-12-02 09:11:55 UTC  APPLY  places=11 changed=4 page_sha256=86fbd6f01f72926ecec10b508c59c393306053df16ffd7e7f231cf060a689f68 answers_sha256=bdc0f829205a3cc03741016dff7d5001fe04dd7d75550f74260505a0eeca389b unknown_commands=0
2026-12-02 09:11:56 UTC  DONE  all conditions hold
2026-12-02 09:35:46 UTC  DONE  all conditions hold
```
