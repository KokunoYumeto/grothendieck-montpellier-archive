# How the run worked: Q12s_10_12_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_10_12_140

Page: cote 12, scan 140. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:50 UTC  PLACES  places=14 pictures=6 his=1 placed_by_map=30
2026-12-02 15:49:20 UTC  CROP  P01 P01_c01.jpg scan_box=1211,127,1358,228 size=700x481
2026-12-02 15:49:20 UTC  CROP  P05 P05_c01.jpg scan_box=335,443,656,522 size=700x172
2026-12-02 15:49:21 UTC  CROP  P09 P09_c01.jpg scan_box=1201,594,1636,686 size=700x148
2026-12-02 15:49:21 UTC  CROP  P10 P10_c01.jpg scan_box=939,641,1399,735 size=700x143
2026-12-02 15:49:21 UTC  CROP  P11 P11_c01.jpg scan_box=1092,709,1279,786 size=700x288
2026-12-02 15:49:21 UTC  CROP  P12 P12_c01.jpg scan_box=1447,727,1681,799 size=700x215
2026-12-02 15:49:22 UTC  CROP  P14 P14_c01.jpg scan_box=787,785,988,862 size=700x268
2026-12-02 15:49:22 UTC  CROP  P17 P17_c01.jpg scan_box=451,1014,740,1130 size=700x281
2026-12-02 15:49:22 UTC  CROP  P18 P18_c01.jpg scan_box=457,1013,1128,1123 size=700x115
2026-12-02 15:49:22 UTC  CROP  P21 P21_c01.jpg scan_box=275,1187,497,1285 size=700x309
2026-12-02 15:49:22 UTC  CROP  P23 P23_c01.jpg scan_box=618,1336,1018,1598 size=700x458
2026-12-02 15:49:23 UTC  CROP  P24 P24_c01.jpg scan_box=456,1591,788,1708 size=700x247
2026-12-02 15:49:23 UTC  CROP  P27 P27_c01.jpg scan_box=267,1953,727,2065 size=700x170
2026-12-02 15:49:23 UTC  CROP  P30 P30_c01.jpg scan_box=1387,2016,1618,2143 size=700x385
2026-12-02 15:50:15 UTC  CROP  P01 P01_c02.jpg scan_box=1228,131,1428,233 size=700x357
2026-12-02 15:50:15 UTC  CROP  X01 X01_c01.jpg scan_box=1110,1103,1259,1158 size=700x258 on=G04
2026-12-02 15:50:15 UTC  CROP  X02 X02_c01.jpg scan_box=758,1200,909,1256 size=700x260 on=G04
2026-12-02 15:52:10 UTC  READINGS  places=14 letters=18 seen_sha256=958c5608d1a08fb21ce388ab3c64debead65c822985be2e843aceccbd09070b4
2026-12-02 15:55:16 UTC  CROP  P15 P15_c01.jpg scan_box=387,869,1064,965 size=700x99 on=G03
2026-12-02 15:55:45 UTC  CROP  X03 X03_c01.jpg scan_box=409,885,557,959 size=700x350 on=G03
2026-12-02 15:58:47 UTC  APPLY  places=14 changed=9 page_sha256=8d3275fa056aa1166a8eae7a9b2abe3a261e45a633176fb402f80955c0704633 answers_sha256=867b61ad7034b9c0b4911f0105fae51b1b34bd95d6559ab2e7c8ad24bd9be3d5 unknown_commands=0
2026-12-02 15:58:47 UTC  DONE  all conditions hold
```
