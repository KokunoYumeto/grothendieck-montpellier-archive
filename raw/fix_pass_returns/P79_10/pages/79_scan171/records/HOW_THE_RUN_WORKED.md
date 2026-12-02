# How the run worked: P79_10_79_171

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_10_79_171

Page: cote 79, scan 171. Written by tools/done.py from out/progress.log, 2026-12-02 08:19:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:02:40 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=10
2026-12-02 08:03:48 UTC  CROP  P01 P01_c01.jpg scan_box=300,88,407,171 size=700x543
2026-12-02 08:03:48 UTC  CROP  P02 P02_c01.jpg scan_box=509,84,651,147 size=700x311
2026-12-02 08:03:48 UTC  CROP  P03 P03_c01.jpg scan_box=623,269,750,520 size=354x700
2026-12-02 08:03:49 UTC  CROP  P03 P03_c02.jpg scan_box=748,448,1041,521 size=700x174
2026-12-02 08:03:49 UTC  CROP  P04 P04_c01.jpg scan_box=272,742,900,978 size=700x263 on=page.jpg
2026-12-02 08:03:49 UTC  CROP  P04 P04_c02.jpg scan_box=896,738,1592,974 size=700x237 on=page.jpg
2026-12-02 08:03:49 UTC  CROP  P06 P06_c01.jpg scan_box=529,1268,643,1501 size=342x700
2026-12-02 08:03:49 UTC  CROP  P06 P06_c02.jpg scan_box=632,1312,923,1503 size=700x459
2026-12-02 08:03:49 UTC  CROP  P08 P08_c01.jpg scan_box=1078,1464,1235,1585 size=700x539
2026-12-02 08:03:49 UTC  CROP  P09 P09_c01.jpg scan_box=485,1722,660,1906 size=666x700
2026-12-02 08:03:50 UTC  CROP  P09 P09_c02.jpg scan_box=751,1702,886,1879 size=534x700
2026-12-02 08:03:50 UTC  CROP  P09 P09_c03.jpg scan_box=911,1706,1226,1879 size=700x384
2026-12-02 08:03:50 UTC  CROP  P10 P10_c01.jpg scan_box=861,2161,973,2295 size=585x700
2026-12-02 08:03:50 UTC  CROP  P10 P10_c02.jpg scan_box=677,2250,864,2341 size=700x341
2026-12-02 08:09:49 UTC  READINGS  places=9 letters=17 seen_sha256=26c8484a20550f178c29076761599812ff8a0a8d7f6d5a8c7bc111ba5737980d
2026-12-02 08:10:09 UTC  CROP  P09 P09_c04.jpg scan_box=265,1785,394,1849 size=700x347
2026-12-02 08:11:03 UTC  APPLY  places=9 changed=2 page_sha256=1be230888c1619ad9ec814287822532b88af0cd50c70909260be8d03e3cf6b1a answers_sha256=ec2896d81f0c6d4a04bb309ef7f8e6b93aeccbb35aca643a9546f5864e9741b0 unknown_commands=0
2026-12-02 08:11:04 UTC  DONE  all conditions hold
2026-12-02 08:19:17 UTC  DONE  all conditions hold
```
