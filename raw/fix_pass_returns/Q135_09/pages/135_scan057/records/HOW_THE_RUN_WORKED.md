# How the run worked: Q135_09_135_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_09_135_057

Page: cote 135, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:11:06 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=29
2026-12-02 13:13:28 UTC  CROP  P04 P04_c01.jpg scan_box=176,211,290,283 size=700x442
2026-12-02 13:13:28 UTC  CROP  P06 P06_c01.jpg scan_box=866,262,1025,349 size=700x383
2026-12-02 13:13:29 UTC  CROP  P07 P07_c01.jpg scan_box=314,438,379,503 size=700x700
2026-12-02 13:13:29 UTC  CROP  P08 P08_c01.jpg scan_box=384,426,516,498 size=700x382
2026-12-02 13:13:29 UTC  CROP  P10 P10_c01.jpg scan_box=313,511,377,578 size=669x700
2026-12-02 13:13:29 UTC  CROP  P11 P11_c01.jpg scan_box=865,489,998,563 size=700x389
2026-12-02 13:13:29 UTC  CROP  P12 P12_c01.jpg scan_box=377,573,504,650 size=700x424
2026-12-02 13:13:29 UTC  CROP  P14 P14_c01.jpg scan_box=426,637,574,716 size=700x374
2026-12-02 13:13:30 UTC  CROP  P15 P15_c01.jpg scan_box=274,707,465,795 size=700x323
2026-12-02 13:13:30 UTC  CROP  P15 P15_c02.jpg scan_box=457,704,801,790 size=700x175
2026-12-02 13:13:30 UTC  CROP  P21 P21_c01.jpg scan_box=330,1107,685,1226 size=700x235
2026-12-02 13:13:30 UTC  CROP  P21 P21_c02.jpg scan_box=1207,1106,1565,1226 size=700x235
2026-12-02 13:13:31 UTC  CROP  P23 P23_c01.jpg scan_box=422,1380,518,1461 size=700x591
2026-12-02 13:13:31 UTC  CROP  P25 P25_c01.jpg scan_box=1478,1523,1586,1606 size=700x538
2026-12-02 13:13:31 UTC  CROP  P26 P26_c01.jpg scan_box=262,1720,395,1798 size=700x411
2026-12-02 13:13:31 UTC  CROP  P27 P27_c01.jpg scan_box=625,1800,966,1895 size=700x195
2026-12-02 13:13:31 UTC  CROP  P27 P27_c02.jpg scan_box=629,1903,966,1994 size=700x189
2026-12-02 13:13:32 UTC  CROP  P27 P27_c03.jpg scan_box=579,1617,1160,1705 size=700x106
2026-12-02 13:13:32 UTC  CROP  P30 P30_c01.jpg scan_box=16,496,278,811 size=582x700 on=G02
2026-12-02 13:15:11 UTC  READINGS  places=15 letters=28 seen_sha256=475f5e2fd7b8bb9343074069c81faab6e42400a1eefc7f1a257546a9be2c7d51
2026-12-02 13:17:18 UTC  CROP  P30 P30_c02.jpg scan_box=20,564,198,713 size=700x586 on=G02
2026-12-02 13:20:32 UTC  APPLY  places=15 changed=5 page_sha256=882c6460e6586ddcf87b64bbe199d19b1dc903478e1119b778e16f583f1a60c7 answers_sha256=0aaa0ae10ec14ca67e51512dbcd3c47e95e10b6ba17d0259cbc0eae9223ad5fe unknown_commands=0
2026-12-02 13:20:32 UTC  DONE  all conditions hold
2026-12-02 13:23:02 UTC  DONE  all conditions hold
```
