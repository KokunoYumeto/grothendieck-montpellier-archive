# How the run worked: Q157x5_87_157-5_436

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_87_157-5_436

Page: cote 157-5, scan 436. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:28 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=33
2026-12-03 15:27:36 UTC  CROP  P03 P03_c01.jpg scan_box=775,152,941,254 size=700x430
2026-12-03 15:27:37 UTC  CROP  P04 P04_c01.jpg scan_box=960,159,1209,241 size=700x231
2026-12-03 15:27:37 UTC  CROP  P07 P07_c01.jpg scan_box=259,450,408,534 size=700x395
2026-12-03 15:27:37 UTC  CROP  P07 P07_c02.jpg scan_box=418,420,767,517 size=700x195
2026-12-03 15:27:37 UTC  CROP  P08 P08_c01.jpg scan_box=607,679,732,750 size=700x398
2026-12-03 15:27:37 UTC  CROP  P09 P09_c01.jpg scan_box=1190,615,1276,693 size=700x635
2026-12-03 15:27:38 UTC  CROP  P10 P10_c01.jpg scan_box=1129,704,1242,796 size=700x570
2026-12-03 15:27:38 UTC  CROP  P11 P11_c01.jpg scan_box=459,886,706,969 size=700x235
2026-12-03 15:27:38 UTC  CROP  P14 P14_c01.jpg scan_box=262,1102,468,1193 size=700x309
2026-12-03 15:27:38 UTC  CROP  P15 P15_c01.jpg scan_box=1449,969,1668,1040 size=700x227
2026-12-03 15:27:39 UTC  CROP  P16 P16_c01.jpg scan_box=650,1219,869,1332 size=700x361
2026-12-03 15:27:39 UTC  CROP  P22 P22_c01.jpg scan_box=313,1700,523,1782 size=700x273
2026-12-03 15:27:40 UTC  CROP  P28 P28_c01.jpg scan_box=1465,1798,1666,1875 size=700x268
2026-12-03 15:27:41 UTC  CROP  P32 P32_c01.jpg scan_box=719,2204,888,2280 size=700x315
2026-12-03 15:29:10 UTC  READINGS  places=13 letters=13 seen_sha256=e5776ea677767d81d225b6336ae9745d80b36d43fece04d7ac774236d41e8c53
2026-12-03 15:29:49 UTC  CROP  X01 X01_c01.jpg scan_box=903,987,1240,1093 size=700x220 on=G02
2026-12-03 15:30:32 UTC  CROP  P28 P28_c02.jpg scan_box=1578,1791,1682,1887 size=700x646 on=page.jpg
2026-12-03 15:31:38 UTC  APPLY  places=13 changed=12 page_sha256=61c3775e6a3d324a2e6c02dde65985a495c6ca7bc6761e71c69c5be2271a5ef6 answers_sha256=c97a88f38c6178d587e3926c9fd28f02580490606a80884cde55d782ef968cfe unknown_commands=0
2026-12-03 15:31:38 UTC  DONE  all conditions hold
```
