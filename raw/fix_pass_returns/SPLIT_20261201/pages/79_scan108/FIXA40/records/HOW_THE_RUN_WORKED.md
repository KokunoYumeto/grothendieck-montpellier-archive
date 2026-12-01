# How the run worked: FIXA40_79_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA40_79_108

Page: cote 79, scan 108. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:19:51 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=10
2026-12-01 15:20:22 UTC  CROP  P03 P03_c01.jpg scan_box=770,149,963,225 size=700x276
2026-12-01 15:20:25 UTC  CROP  P05 P05_c01.jpg scan_box=559,477,792,573 size=700x288
2026-12-01 15:20:27 UTC  CROP  P05 P05_c02.jpg scan_box=932,460,1259,565 size=700x225
2026-12-01 15:20:30 UTC  CROP  P07 P07_c01.jpg scan_box=300,875,485,961 size=700x325
2026-12-01 15:20:31 UTC  CROP  P08 P08_c01.jpg scan_box=698,845,845,932 size=700x414
2026-12-01 15:20:32 UTC  CROP  P09 P09_c01.jpg scan_box=409,971,723,1059 size=700x196
2026-12-01 15:20:33 UTC  CROP  P14 P14_c01.jpg scan_box=259,1350,481,1472 size=700x385
2026-12-01 15:20:34 UTC  CROP  P14 P14_c02.jpg scan_box=937,1300,1158,1469 size=700x535
2026-12-01 15:20:35 UTC  CROP  P14 P14_c03.jpg scan_box=601,1704,878,1806 size=700x258
2026-12-01 15:20:35 UTC  CROP  P15 P15_c01.jpg scan_box=927,1755,1025,1835 size=700x571
2026-12-01 15:20:36 UTC  CROP  P16 P16_c01.jpg scan_box=530,1885,895,1985 size=700x192 on=G05
2026-12-01 15:20:37 UTC  CROP  P16 P16_c02.jpg scan_box=910,1869,1312,1976 size=700x186 on=G05
2026-12-01 15:20:37 UTC  CROP  P18 P18_c01.jpg scan_box=310,2095,515,2174 size=700x270
2026-12-01 15:20:38 UTC  CROP  P19 P19_c01.jpg scan_box=555,2172,792,2275 size=700x304
2026-12-01 15:20:38 UTC  CROP  P19 P19_c02.jpg scan_box=887,2123,1151,2219 size=700x255
2026-12-01 15:20:39 UTC  CROP  P19 P19_c03.jpg scan_box=1203,2124,1495,2226 size=700x245
2026-12-01 15:20:40 UTC  READINGS  places=10 letters=15 seen_sha256=3c3a94ff33ebcf68493e7fa7ef26b4ae44fe24b5042b68c7ee7d2bcecb3018fc
2026-12-01 15:20:51 UTC  CROP  P14 P14_c04.jpg scan_box=961,1501,1615,1634 size=700x142
2026-12-01 15:20:51 UTC  CROP  P14 P14_c05.jpg scan_box=611,1628,1079,1743 size=700x172
2026-12-01 15:20:52 UTC  CROP  P19 P19_c04.jpg scan_box=887,2166,985,2242 size=700x543
2026-12-01 15:20:53 UTC  CROP  P05 P05_c03.jpg scan_box=1050,454,1198,560 size=700x501
2026-12-01 15:21:33 UTC  APPLY  places=10 changed=4 page_sha256=a7af7131007f20d7b4a967a6c6df76131e7834c8403b6654b84452d01c75a789 answers_sha256=797a25cfd992c28894e95926c9cb41552a0f56b0f1750eb34ea142f680e5c4c4 unknown_commands=0
2026-12-01 15:21:47 UTC  DONE  all conditions hold
2026-12-01 15:46:26 UTC  DONE  all conditions hold
```
