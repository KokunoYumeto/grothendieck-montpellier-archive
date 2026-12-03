# How the run worked: Q157x3_25_157-3_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_25_157-3_124

Page: cote 157-3, scan 124. Written by tools/done.py from out/progress.log, 2026-12-03 17:12:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:07:09 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=19
2026-12-03 17:08:09 UTC  CROP  P01 P01_c01.jpg scan_box=733,180,887,278 size=700x445
2026-12-03 17:08:09 UTC  CROP  P01 P01_c02.jpg scan_box=912,169,1197,289 size=700x295
2026-12-03 17:08:09 UTC  CROP  P02 P02_c01.jpg scan_box=542,407,673,496 size=700x476
2026-12-03 17:08:10 UTC  CROP  P02 P02_c02.jpg scan_box=1239,363,1555,483 size=700x266
2026-12-03 17:08:10 UTC  CROP  P03 P03_c01.jpg scan_box=705,465,948,564 size=700x285
2026-12-03 17:08:10 UTC  CROP  P05 P05_c01.jpg scan_box=1323,450,1515,529 size=700x288
2026-12-03 17:08:10 UTC  CROP  P11 P11_c01.jpg scan_box=824,905,1272,1029 size=700x194
2026-12-03 17:08:11 UTC  CROP  P11 P11_c02.jpg scan_box=1485,855,1663,1015 size=700x629
2026-12-03 17:08:11 UTC  CROP  P18 P18_c01.jpg scan_box=221,2117,457,2242 size=700x371
2026-12-03 17:08:11 UTC  CROP  P19 P19_c01.jpg scan_box=503,2094,649,2202 size=700x518
2026-12-03 17:08:42 UTC  CROP  P18 P18_c02.jpg scan_box=1341,1956,1504,2049 size=700x399
2026-12-03 17:08:58 UTC  READINGS  places=7 letters=7 seen_sha256=8a092ac5b45d594149c121a1217cda5729af48c95669ba44a7e64f64ed6f9072
2026-12-03 17:09:41 UTC  CROP  X01 X01_c01.jpg scan_box=345,1863,453,1922 size=700x382 on=G04
2026-12-03 17:09:41 UTC  CROP  P07 P07_c01.jpg scan_box=1078,533,1182,611 size=700x525 on=G01
2026-12-03 17:09:41 UTC  CROP  X02 X02_c01.jpg scan_box=1307,2165,1621,2233 size=700x152 on=G04
2026-12-03 17:11:29 UTC  APPLY  places=7 changed=7 page_sha256=25f0a1d92c596bbc881e30adc291ac7c0ea5735d9eae20e02e72737890801635 answers_sha256=6e7583d0120cd8aaa2f3e37cfdb8a61a52a5efd5666043d4a59fec27a16851b3 unknown_commands=1
2026-12-03 17:11:29 UTC  DONE  all conditions hold
2026-12-03 17:12:16 UTC  APPLY  places=7 changed=7 page_sha256=7430939583307f2258650211e2b0d9e32e1aa99d1dc39447430ce7db6605a67d answers_sha256=4edbdb5de8575c9a399bc302df64ca754cb0ec69113cdadc40cd5dfc92b10ea0 unknown_commands=0
2026-12-03 17:12:16 UTC  DONE  all conditions hold
```
