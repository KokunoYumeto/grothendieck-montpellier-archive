# How the run worked: Q156x6_04_156-6_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_04_156-6_051

Page: cote 156-6, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 09:33:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:05:24 UTC  PLACES  places=15 pictures=5 his=2 placed_by_map=18
2026-12-03 09:06:11 UTC  CROP  P01 P01_c01.jpg scan_box=334,96,430,163 size=700x489
2026-12-03 09:06:11 UTC  CROP  P02 P02_c01.jpg scan_box=889,99,1005,158 size=700x356
2026-12-03 09:06:12 UTC  CROP  P04 P04_c01.jpg scan_box=968,319,1060,387 size=700x517
2026-12-03 09:06:12 UTC  CROP  P05 P05_c01.jpg scan_box=488,391,651,492 size=700x434
2026-12-03 09:06:12 UTC  CROP  P06 P06_c01.jpg scan_box=1211,401,1362,471 size=700x325
2026-12-03 09:06:12 UTC  CROP  P07 P07_c01.jpg scan_box=610,517,934,628 size=700x240
2026-12-03 09:06:12 UTC  CROP  P10 P10_c01.jpg scan_box=1014,895,1161,965 size=700x333
2026-12-03 09:06:12 UTC  CROP  P11 P11_c01.jpg scan_box=764,1200,862,1357 size=437x700
2026-12-03 09:06:13 UTC  CROP  P12 P12_c01.jpg scan_box=361,1628,467,1703 size=700x495
2026-12-03 09:06:13 UTC  CROP  P14 P14_c01.jpg scan_box=534,1709,743,1799 size=700x301
2026-12-03 09:06:13 UTC  CROP  P16 P16_c01.jpg scan_box=850,1985,1175,2088 size=700x222
2026-12-03 09:06:13 UTC  CROP  P17 P17_c01.jpg scan_box=1125,2069,1228,2143 size=700x503
2026-12-03 09:06:13 UTC  CROP  P18 P18_c01.jpg scan_box=457,2161,556,2246 size=700x601
2026-12-03 09:06:13 UTC  CROP  P18 P18_c02.jpg scan_box=549,2239,667,2359 size=688x700
2026-12-03 09:06:13 UTC  CROP  P18 P18_c03.jpg scan_box=1110,2203,1214,2267 size=700x431
2026-12-03 09:06:39 UTC  CROP  P19 P19_c01.jpg scan_box=11,7,506,590 size=594x700 on=page.jpg
2026-12-03 09:06:39 UTC  CROP  P19 P19_c02.jpg scan_box=7,219,429,567 size=700x577 on=G01
2026-12-03 09:06:39 UTC  CROP  P01 P01_c02.jpg scan_box=473,71,1246,173 size=700x92
2026-12-03 09:09:18 UTC  READINGS  places=15 letters=28 seen_sha256=e8445bd0a0cc40ce43af9ef6290a4cae97baea4573194e8bf44e8746996495cf
2026-12-03 09:11:31 UTC  CROP  P08 P08_c01.jpg scan_box=656,646,904,733 size=700x246
2026-12-03 09:12:05 UTC  CROP  X01 X01_c01.jpg scan_box=826,648,904,730 size=666x700 on=G02
2026-12-03 09:13:27 UTC  APPLY  places=15 changed=10 page_sha256=396e2f0f5993d368abb4714ee9edc3ac5f4d42a8db040d10bbe095912a678388 answers_sha256=ef3882b2ca71f09f2b5a5f0dfc18086c97e00b5a75956bae2993a6a843e43e5f unknown_commands=0
2026-12-03 09:13:27 UTC  DONE  all conditions hold
2026-12-03 09:33:10 UTC  DONE  all conditions hold
```
