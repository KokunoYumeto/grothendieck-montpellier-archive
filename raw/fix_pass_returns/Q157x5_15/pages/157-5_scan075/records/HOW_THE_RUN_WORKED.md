# How the run worked: Q157x5_15_157-5_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_15_157-5_075

Page: cote 157-5, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:14 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-03 15:46:22 UTC  CROP  P01 P01_c01.jpg scan_box=349,109,548,176 size=700x236
2026-12-03 15:46:23 UTC  CROP  P03 P03_c01.jpg scan_box=844,197,943,250 size=700x375
2026-12-03 15:46:23 UTC  CROP  P06 P06_c01.jpg scan_box=803,688,909,755 size=700x442
2026-12-03 15:46:23 UTC  CROP  P07 P07_c01.jpg scan_box=936,667,1107,739 size=700x295
2026-12-03 15:46:24 UTC  CROP  P08 P08_c01.jpg scan_box=1131,607,1585,712 size=700x162
2026-12-03 15:46:24 UTC  CROP  P12 P12_c01.jpg scan_box=697,1440,790,1519 size=700x595
2026-12-03 15:46:25 UTC  CROP  P14 P14_c01.jpg scan_box=294,1620,413,1731 size=700x653
2026-12-03 15:46:25 UTC  CROP  P16 P16_c01.jpg scan_box=1201,1629,1428,1709 size=700x247
2026-12-03 15:46:25 UTC  CROP  P17 P17_c01.jpg scan_box=680,1759,1039,1859 size=700x195
2026-12-03 15:46:25 UTC  CROP  P19 P19_c01.jpg scan_box=1298,2092,1661,2182 size=700x174
2026-12-03 15:46:26 UTC  CROP  P20 P20_c01.jpg scan_box=504,2248,891,2319 size=700x128
2026-12-03 15:48:11 UTC  READINGS  places=11 letters=11 seen_sha256=ed22d78472a6a1d57ebb0b0ad44fb173c9570c6c48371404f51f99d51b9f12be
2026-12-03 15:49:39 UTC  CROP  P14 P14_c02.jpg scan_box=428,1600,549,1658 size=700x336
2026-12-03 15:51:35 UTC  APPLY  places=11 changed=10 page_sha256=25ee5ed56d19169dc4e030edede031b0c51116ceef8e0b1aaf3a6a3287118fc9 answers_sha256=1f90223540aa671f14f5cc39c751d08083dc8016de6242b7286b5e0e3ef552d1 unknown_commands=0
2026-12-03 15:51:35 UTC  DONE  all conditions hold
```
