# How the run worked: Q19_06_19_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_06_19_034

Page: cote 19, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:56 UTC.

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
| a letter | 3 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:21 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=8
2026-12-02 08:42:15 UTC  CROP  P01 P01_c01.jpg scan_box=253,67,586,173 size=700x223
2026-12-02 08:42:15 UTC  CROP  P01 P01_c02.jpg scan_box=957,407,1333,523 size=700x216
2026-12-02 08:42:15 UTC  CROP  P02 P02_c01.jpg scan_box=909,648,1314,851 size=700x351
2026-12-02 08:42:16 UTC  CROP  P03 P03_c01.jpg scan_box=396,1245,976,1350 size=700x127
2026-12-02 08:42:16 UTC  CROP  P04 P04_c01.jpg scan_box=306,1361,877,1471 size=700x135
2026-12-02 08:42:16 UTC  CROP  P05 P05_c01.jpg scan_box=527,1466,1023,1629 size=700x230
2026-12-02 08:42:16 UTC  CROP  P06 P06_c01.jpg scan_box=721,1682,1101,1803 size=700x223
2026-12-02 08:42:16 UTC  CROP  P06 P06_c02.jpg scan_box=1157,1682,1654,1796 size=700x161
2026-12-02 08:42:16 UTC  CROP  P07 P07_c01.jpg scan_box=464,1797,792,1881 size=700x179
2026-12-02 08:42:17 UTC  CROP  P07 P07_c02.jpg scan_box=1141,1796,1495,1893 size=700x192 on=G05
2026-12-02 08:42:17 UTC  CROP  P08 P08_c01.jpg scan_box=713,1960,1006,2055 size=700x227
2026-12-02 08:42:17 UTC  CROP  P09 P09_c01.jpg scan_box=35,650,224,832 size=700x674 on=G02
2026-12-02 08:43:09 UTC  READINGS  places=9 letters=17 seen_sha256=e96cf3a27917d3b31aae00b3337ad98698aff46203e7fb5c74b8359c57f05389
2026-12-02 08:44:55 UTC  APPLY  places=9 changed=5 page_sha256=5ca016547494c92e3828c87161de42beb1135b6d291a1e646ba7efd51d1b8938 answers_sha256=c3315f3692fc288918a349b4cd1ec2a6975a0ac1b57a2d63f297236990d7d16f unknown_commands=0
2026-12-02 08:44:55 UTC  DONE  all conditions hold
2026-12-02 08:53:56 UTC  DONE  all conditions hold
```
