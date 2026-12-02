# How the run worked: Q87_05_87_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_05_87_029

Page: cote 87, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:59 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=28
2026-12-02 09:05:09 UTC  CROP  P01 P01_c01.jpg scan_box=764,129,990,196 size=700x208
2026-12-02 09:05:09 UTC  CROP  P05 P05_c01.jpg scan_box=576,363,774,473 size=700x389
2026-12-02 09:05:09 UTC  CROP  P09 P09_c01.jpg scan_box=1028,496,1251,560 size=700x201
2026-12-02 09:05:09 UTC  CROP  P10 P10_c01.jpg scan_box=165,576,639,680 size=700x154
2026-12-02 09:05:09 UTC  CROP  P12 P12_c01.jpg scan_box=610,657,679,750 size=519x700
2026-12-02 09:05:09 UTC  CROP  P13 P13_c01.jpg scan_box=1428,756,1574,843 size=700x417
2026-12-02 09:05:10 UTC  CROP  P18 P18_c01.jpg scan_box=887,1249,1011,1345 size=700x542
2026-12-02 09:05:10 UTC  CROP  P20 P20_c01.jpg scan_box=316,1347,634,1412 size=700x143
2026-12-02 09:05:10 UTC  CROP  P21 P21_c01.jpg scan_box=731,1371,1044,1436 size=700x145
2026-12-02 09:05:10 UTC  CROP  P24 P24_c01.jpg scan_box=288,1618,359,1675 size=700x562
2026-12-02 09:05:10 UTC  CROP  P26 P26_c01.jpg scan_box=1416,1953,1633,2029 size=700x245
2026-12-02 09:05:10 UTC  CROP  P28 P28_c01.jpg scan_box=385,2127,595,2228 size=700x337
2026-12-02 09:05:10 UTC  CROP  X01 X01_c01.jpg scan_box=235,1790,811,1876 size=700x105 on=G05
2026-12-02 09:06:12 UTC  READINGS  places=12 letters=23 seen_sha256=59fcca01680d82d1a1319c89afef28f10eaf36a1718dfe793c8cbb4ffa87a3a5
2026-12-02 09:07:52 UTC  APPLY  places=12 changed=6 page_sha256=510a7061a2494fec554387e570ac08e64493b25334ec1c12798aaec4f1fb7b0e answers_sha256=9fd5fb170c873ac856a653156a898e202f490213f8c45f79b14df15f90793f63 unknown_commands=0
2026-12-02 09:07:52 UTC  DONE  all conditions hold
2026-12-02 09:21:00 UTC  DONE  all conditions hold
2026-12-02 09:24:31 UTC  DONE  all conditions hold
```
