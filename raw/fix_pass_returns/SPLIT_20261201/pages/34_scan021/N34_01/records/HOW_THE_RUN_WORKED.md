# How the run worked: N34_01_34_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_01_34_021

Page: cote 34, scan 21. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:49:11 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=9
2026-12-01 17:49:54 UTC  CROP  P03 P03_c01.jpg scan_box=616,310,1033,388 size=700x131
2026-12-01 17:49:54 UTC  CROP  P10 P10_c01.jpg scan_box=642,855,975,932 size=700x162
2026-12-01 17:49:54 UTC  CROP  P10 P10_c02.jpg scan_box=983,833,1295,908 size=700x168
2026-12-01 17:49:55 UTC  CROP  P12 P12_c01.jpg scan_box=1000,885,1151,951 size=700x306
2026-12-01 17:49:55 UTC  CROP  P13 P13_c01.jpg scan_box=441,993,544,1055 size=700x421
2026-12-01 17:49:56 UTC  CROP  P14 P14_c01.jpg scan_box=493,1092,715,1175 size=700x262
2026-12-01 17:49:56 UTC  CROP  P24 P24_c01.jpg scan_box=578,1905,845,1981 size=700x199
2026-12-01 17:49:56 UTC  CROP  P27 P27_c01.jpg scan_box=648,2064,865,2128 size=700x206
2026-12-01 17:50:27 UTC  CROP  P12 P12_c02.jpg scan_box=846,888,970,958 size=700x395
2026-12-01 17:50:27 UTC  CROP  P10 P10_c03.jpg scan_box=661,779,894,879 size=700x300
2026-12-01 17:51:00 UTC  READINGS  places=7 letters=13 seen_sha256=7a180bec79d034642bf1201651dceb417ac312537aa2767d138c336503a74f4f
2026-12-01 17:51:43 UTC  CROP  P10 P10_c04.jpg scan_box=521,776,996,908 size=700x195
2026-12-01 17:53:20 UTC  APPLY  places=7 changed=4 page_sha256=674d796e9c6b54710e7bd5e6b85666586a329e522d05efebdb9a6f8df9db3094 answers_sha256=ceb85ccd82541b75c6888d5d14b2bfff1cc65787cfd94598bbb712e1e2d20d6c unknown_commands=0
2026-12-01 17:53:20 UTC  DONE  all conditions hold
2026-12-01 18:08:03 UTC  DONE  all conditions hold
```
