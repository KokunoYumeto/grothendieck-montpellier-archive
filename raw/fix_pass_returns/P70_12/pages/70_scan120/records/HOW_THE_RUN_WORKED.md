# How the run worked: P70_12_70_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_12_70_120

Page: cote 70, scan 120. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:38 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=16
2026-12-02 08:13:57 UTC  CROP  P01 P01_c01.jpg scan_box=346,38,694,139 size=700x203
2026-12-02 08:13:57 UTC  CROP  P02 P02_c01.jpg scan_box=1098,143,1219,221 size=700x451
2026-12-02 08:13:57 UTC  CROP  P03 P03_c01.jpg scan_box=270,333,531,442 size=700x292
2026-12-02 08:13:57 UTC  CROP  P04 P04_c01.jpg scan_box=726,418,901,536 size=700x472
2026-12-02 08:13:58 UTC  CROP  P06 P06_c01.jpg scan_box=270,642,492,718 size=700x240
2026-12-02 08:13:58 UTC  CROP  P07 P07_c01.jpg scan_box=1461,672,1664,778 size=700x366
2026-12-02 08:13:58 UTC  CROP  P08 P08_c01.jpg scan_box=433,811,715,890 size=700x196
2026-12-02 08:13:58 UTC  CROP  P09 P09_c01.jpg scan_box=554,881,804,965 size=700x235
2026-12-02 08:13:58 UTC  CROP  P09 P09_c02.jpg scan_box=841,860,1100,950 size=700x243
2026-12-02 08:13:58 UTC  CROP  P09 P09_c03.jpg scan_box=1157,822,1482,949 size=700x274
2026-12-02 08:13:58 UTC  CROP  P10 P10_c01.jpg scan_box=267,950,523,1129 size=700x489
2026-12-02 08:13:59 UTC  CROP  P11 P11_c01.jpg scan_box=541,958,1037,1037 size=700x111
2026-12-02 08:13:59 UTC  CROP  P13 P13_c01.jpg scan_box=1364,973,1668,1266 size=700x675
2026-12-02 08:13:59 UTC  CROP  P13 P13_c02.jpg scan_box=1005,1176,1301,1280 size=700x246
2026-12-02 08:13:59 UTC  CROP  P14 P14_c01.jpg scan_box=832,1499,1289,1614 size=700x176
2026-12-02 08:13:59 UTC  CROP  P14 P14_c02.jpg scan_box=851,1612,1438,1733 size=700x144
2026-12-02 08:13:59 UTC  CROP  P15 P15_c01.jpg scan_box=649,1722,762,1802 size=700x496
2026-12-02 08:14:00 UTC  CROP  P16 P16_c01.jpg scan_box=260,1272,598,1429 size=700x325
2026-12-02 08:14:00 UTC  CROP  P16 P16_c02.jpg scan_box=294,1437,858,1527 size=700x112
2026-12-02 08:16:09 UTC  READINGS  places=16 letters=31 seen_sha256=bff110f8bdcaeda9eb8eb7995fa7f74a6fe225b5225235861c01adf5703990d9
2026-12-02 08:18:38 UTC  CROP  P13 P13_c03.jpg scan_box=1433,1069,1668,1171 size=700x304
2026-12-02 08:22:01 UTC  APPLY  places=16 changed=10 page_sha256=a8ab3fdc6eaf42d573406b0b7443d3f4f7e454085c1a9d1d7ef1fe50252e6528 answers_sha256=6da628eee8ea5c22b58129235bfe34593467de61c58633a5b189459ad36d1d01 unknown_commands=0
2026-12-02 08:22:02 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:22:43 UTC  CROP  X01 X01_c01.jpg scan_box=1407,324,1661,434 size=700x303 on=G02
2026-12-02 08:23:34 UTC  APPLY  places=16 changed=10 page_sha256=a8ab3fdc6eaf42d573406b0b7443d3f4f7e454085c1a9d1d7ef1fe50252e6528 answers_sha256=6da628eee8ea5c22b58129235bfe34593467de61c58633a5b189459ad36d1d01 unknown_commands=0
2026-12-02 08:23:35 UTC  DONE  all conditions hold
2026-12-02 08:29:30 UTC  DONE  all conditions hold
2026-12-02 08:32:29 UTC  DONE  all conditions hold
```
