# How the run worked: Q157x5_92_157-5_461

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_92_157-5_461

Page: cote 157-5, scan 461. Written by tools/done.py from out/progress.log, 2026-12-03 15:40:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: P26 (none (G03 x0.71)), P28 (none (G03 x0.71)).

## The log

```
2026-12-03 15:31:59 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=32
2026-12-03 15:33:24 UTC  CROP  P02 P02_c01.jpg scan_box=811,54,985,136 size=700x330
2026-12-03 15:33:24 UTC  CROP  P03 P03_c01.jpg scan_box=373,113,698,213 size=700x215
2026-12-03 15:33:25 UTC  CROP  P04 P04_c01.jpg scan_box=578,143,761,220 size=700x295
2026-12-03 15:33:26 UTC  CROP  P07 P07_c01.jpg scan_box=216,413,327,500 size=700x549
2026-12-03 15:33:26 UTC  CROP  P09 P09_c01.jpg scan_box=868,390,1014,485 size=700x455
2026-12-03 15:33:27 UTC  CROP  P10 P10_c01.jpg scan_box=629,498,760,590 size=700x492
2026-12-03 15:33:28 UTC  CROP  P11 P11_c01.jpg scan_box=542,599,717,695 size=700x384
2026-12-03 15:33:28 UTC  CROP  P13 P13_c01.jpg scan_box=810,749,961,842 size=700x431
2026-12-03 15:33:29 UTC  CROP  P15 P15_c01.jpg scan_box=895,837,1061,928 size=700x384
2026-12-03 15:33:30 UTC  CROP  P17 P17_c01.jpg scan_box=480,1072,687,1160 size=700x298
2026-12-03 15:33:30 UTC  CROP  P20 P20_c01.jpg scan_box=449,1362,592,1459 size=700x475
2026-12-03 15:33:31 UTC  CROP  P22 P22_c01.jpg scan_box=407,1611,587,1707 size=700x373
2026-12-03 15:33:32 UTC  CROP  P25 P25_c01.jpg scan_box=968,1904,1172,2036 size=700x453
2026-12-03 15:33:33 UTC  CROP  P33 P33_c01.jpg scan_box=173,2050,500,2356 size=700x655
2026-12-03 15:33:33 UTC  CROP  P33 P33_c02.jpg scan_box=473,1930,876,2238 size=700x535 on=G03
2026-12-03 15:33:34 UTC  CROP  P33 P33_c03.jpg scan_box=774,1780,1184,2047 size=700x456 on=G03
2026-12-03 15:35:02 UTC  CROP  P33 P33_c04.jpg scan_box=3,2061,518,2356 size=700x401 on=page.jpg
2026-12-03 15:36:25 UTC  READINGS  places=16 letters=16 seen_sha256=af205b9b7fb30b1daab0b666dac5577cc32ed9a6a235f8b965189ec47f9fc774
2026-12-03 15:38:06 UTC  CROP  X01 X01_c01.jpg scan_box=504,1803,619,1906 size=700x627 on=G03
2026-12-03 15:40:07 UTC  APPLY  places=16 changed=12 page_sha256=acf606482232c54a84017ed00ad9fc032ab6acf53b67588e348dc22a93e26ce6 answers_sha256=e796a7951c049c721976a07d94c67d3298079e3a6a760944af2de7691a693351 unknown_commands=0
2026-12-03 15:40:08 UTC  DONE  all conditions hold
```
