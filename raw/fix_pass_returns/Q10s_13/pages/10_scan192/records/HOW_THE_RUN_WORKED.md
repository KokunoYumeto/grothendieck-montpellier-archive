# How the run worked: Q10s_13_10_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_13_10_192

Page: cote 10, scan 192. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:41 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=19
2026-12-02 15:58:12 UTC  CROP  P01 P01_c01.jpg scan_box=227,58,312,142 size=700x692
2026-12-02 15:58:12 UTC  CROP  P02 P02_c01.jpg scan_box=393,56,532,155 size=700x499
2026-12-02 15:58:12 UTC  CROP  P02 P02_c02.jpg scan_box=540,59,692,200 size=700x649
2026-12-02 15:58:12 UTC  CROP  P03 P03_c01.jpg scan_box=1378,89,1464,159 size=700x570
2026-12-02 15:58:13 UTC  CROP  P04 P04_c01.jpg scan_box=824,187,1226,274 size=700x151
2026-12-02 15:58:13 UTC  CROP  X01 X01_c01.jpg scan_box=1274,192,1531,270 size=700x212 on=G01
2026-12-02 15:58:13 UTC  CROP  P05 P05_c01.jpg scan_box=575,418,779,500 size=700x281
2026-12-02 15:58:13 UTC  CROP  P06 P06_c01.jpg scan_box=1269,415,1363,484 size=700x514
2026-12-02 15:58:13 UTC  CROP  P07 P07_c01.jpg scan_box=1380,396,1476,499 size=652x700
2026-12-02 15:58:14 UTC  CROP  P08 P08_c01.jpg scan_box=928,661,1024,729 size=700x496
2026-12-02 15:58:14 UTC  CROP  P09 P09_c01.jpg scan_box=546,755,860,819 size=700x143
2026-12-02 15:58:14 UTC  CROP  P10 P10_c01.jpg scan_box=864,1101,1128,1172 size=700x188
2026-12-02 15:58:14 UTC  CROP  P11 P11_c01.jpg scan_box=1338,1091,1613,1203 size=700x285
2026-12-02 15:58:14 UTC  CROP  P13 P13_c01.jpg scan_box=1228,1303,1466,1393 size=700x265
2026-12-02 15:58:14 UTC  CROP  P15 P15_c01.jpg scan_box=666,1544,817,1637 size=700x431
2026-12-02 15:58:15 UTC  CROP  P17 P17_c01.jpg scan_box=499,1777,939,1900 size=700x196
2026-12-02 15:59:29 UTC  CROP  P04 P04_c02.jpg scan_box=824,203,914,277 size=700x576
2026-12-02 15:59:53 UTC  READINGS  places=14 letters=18 seen_sha256=8549dca097649297867313e461d1717f4a100fa6da673ab4736338c7d11a781f
2026-12-02 16:02:09 UTC  APPLY  places=14 changed=6 page_sha256=6616c5929989223b5af159078dd7304b51774116d36d963906ed57ec46e0e459 answers_sha256=e257072fbe1db60dbd7e407337dccc2976e82858f95f8783889acde127d1dc08 unknown_commands=0
2026-12-02 16:02:09 UTC  DONE  all conditions hold
2026-12-02 16:03:41 UTC  DONE  all conditions hold
```
