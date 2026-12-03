# How the run worked: Q157x5_59_157-5_296

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_59_157-5_296

Page: cote 157-5, scan 296. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:30:17 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=23
2026-12-03 18:30:56 UTC  CROP  P03 P03_c01.jpg scan_box=927,145,1064,240 size=700x485
2026-12-03 18:30:56 UTC  CROP  P05 P05_c01.jpg scan_box=656,536,736,627 size=615x700
2026-12-03 18:30:57 UTC  CROP  P08 P08_c01.jpg scan_box=1137,715,1325,786 size=700x264
2026-12-03 18:30:57 UTC  CROP  P09 P09_c01.jpg scan_box=1331,657,1571,779 size=700x356
2026-12-03 18:30:57 UTC  CROP  P12 P12_c01.jpg scan_box=1092,1115,1250,1192 size=700x341
2026-12-03 18:30:57 UTC  CROP  P15 P15_c01.jpg scan_box=803,1781,977,1879 size=700x394
2026-12-03 18:30:57 UTC  CROP  P17 P17_c01.jpg scan_box=632,1928,784,2037 size=700x502
2026-12-03 18:30:57 UTC  CROP  P19 P19_c01.jpg scan_box=899,2023,1350,2116 size=700x144
2026-12-03 18:30:58 UTC  CROP  P23 P23_c01.jpg scan_box=1603,2155,1671,2263 size=441x700
2026-12-03 18:30:58 UTC  CROP  P24 P24_c01.jpg scan_box=21,1886,282,2323 size=418x700 on=G06
2026-12-03 18:32:16 UTC  READINGS  places=10 letters=10 seen_sha256=2b3fa32e086697be13c757eec00db26cbd0114c1308ae9787e63a1506a8189ed
2026-12-03 18:33:31 UTC  CROP  P09 P09_c02.jpg scan_box=1458,703,1656,779 size=700x269
2026-12-03 18:33:31 UTC  CROP  P24 P24_c02.jpg scan_box=75,2169,264,2323 size=700x570 on=G06
2026-12-03 18:34:27 UTC  CROP  X01 X01_c01.jpg scan_box=347,1984,460,2063 size=700x489 on=G06
2026-12-03 18:35:34 UTC  APPLY  places=10 changed=11 page_sha256=e048c4cdaca4f99e339337802897f58b218f8fb83d5dae505e51b2a46dc474f3 answers_sha256=1b49509b474592d3f6ddc60e5a08efd85620082a672f8d88daa33748ac21580d unknown_commands=0
2026-12-03 18:35:34 UTC  DONE  all conditions hold
2026-12-03 18:39:36 UTC  APPLY  places=10 changed=11 page_sha256=3413117945d89430d59f2b2d71bbd46ea9e563402353de5019479f6a97ed0412 answers_sha256=0d4cf4d87fa12d4aadaff0a0c017e62313e192d79def2c89ae04afa6e0c0582e unknown_commands=0
2026-12-03 18:39:36 UTC  DONE  all conditions hold
2026-12-03 18:49:18 UTC  DONE  all conditions hold
```
