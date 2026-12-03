# How the run worked: Q157x4_27_157-4_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_27_157-4_137

Page: cote 157-4, scan 137. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:37 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=24
2026-12-03 20:14:46 UTC  CROP  P01 P01_c01.jpg scan_box=569,132,1003,275 size=700x231
2026-12-03 20:14:46 UTC  CROP  P01 P01_c02.jpg scan_box=1058,216,1666,340 size=700x143
2026-12-03 20:14:46 UTC  CROP  P02 P02_c01.jpg scan_box=328,665,606,763 size=700x247
2026-12-03 20:14:46 UTC  CROP  P03 P03_c01.jpg scan_box=1201,579,1666,699 size=700x181
2026-12-03 20:14:46 UTC  CROP  P05 P05_c01.jpg scan_box=985,780,1136,883 size=700x477
2026-12-03 20:14:46 UTC  CROP  P06 P06_c01.jpg scan_box=1513,737,1664,854 size=700x542
2026-12-03 20:14:47 UTC  CROP  P10 P10_c01.jpg scan_box=597,1539,742,1653 size=700x550
2026-12-03 20:14:47 UTC  CROP  P13 P13_c01.jpg scan_box=370,1777,622,1897 size=700x333
2026-12-03 20:14:47 UTC  CROP  P14 P14_c01.jpg scan_box=496,1756,719,1884 size=700x402
2026-12-03 20:14:56 UTC  CROP  P16 P16_c01.jpg scan_box=1294,1790,1476,1893 size=700x396
2026-12-03 20:14:56 UTC  CROP  P17 P17_c01.jpg scan_box=273,1955,453,2064 size=700x424
2026-12-03 20:14:56 UTC  CROP  P19 P19_c01.jpg scan_box=663,1995,888,2100 size=700x327
2026-12-03 20:14:56 UTC  CROP  P21 P21_c01.jpg scan_box=1454,2087,1648,2195 size=700x390
2026-12-03 20:14:56 UTC  CROP  P22 P22_c01.jpg scan_box=348,2218,568,2311 size=700x296
2026-12-03 20:14:56 UTC  CROP  P25 P25_c01.jpg scan_box=1383,117,1669,240 size=700x301 on=G01
2026-12-03 20:15:12 UTC  READINGS  places=13 letters=13 seen_sha256=f454614d1637543566f876018dfa60764394847edfca2bebda882f52e25e7b9e
2026-12-03 20:15:18 UTC  CROP  X01 X01_c01.jpg scan_box=1321,2106,1485,2202 size=700x410 on=G03
2026-12-03 20:15:49 UTC  APPLY  places=13 changed=8 page_sha256=427c0cabd3ad890234b5dccbf7a491e7fecc7913eaf446d1108c2ac5bccf1197 answers_sha256=ad006e935daa02b9166362213eb51256e8f2ae196316ce773729e26bd90ed23c unknown_commands=0
2026-12-03 20:15:49 UTC  DONE  all conditions hold
2026-12-03 20:17:58 UTC  DONE  all conditions hold
```
