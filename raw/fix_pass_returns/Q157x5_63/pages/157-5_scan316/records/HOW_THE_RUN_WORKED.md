# How the run worked: Q157x5_63_157-5_316

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_63_157-5_316

Page: cote 157-5, scan 316. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:46 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=22
2026-12-03 15:19:27 UTC  CROP  P02 P02_c01.jpg scan_box=214,142,567,265 size=700x244
2026-12-03 15:19:27 UTC  CROP  P03 P03_c01.jpg scan_box=723,237,1176,329 size=700x142
2026-12-03 15:19:28 UTC  CROP  P05 P05_c01.jpg scan_box=1340,562,1667,659 size=700x208
2026-12-03 15:19:28 UTC  CROP  P06 P06_c01.jpg scan_box=951,646,1272,756 size=700x240
2026-12-03 15:19:28 UTC  CROP  P08 P08_c01.jpg scan_box=459,611,834,760 size=700x278
2026-12-03 15:19:29 UTC  CROP  P08 P08_c02.jpg scan_box=254,811,827,989 size=700x217
2026-12-03 15:19:29 UTC  CROP  P09 P09_c01.jpg scan_box=261,1111,550,1235 size=700x300
2026-12-03 15:19:29 UTC  CROP  P10 P10_c01.jpg scan_box=1159,1075,1371,1197 size=700x403
2026-12-03 15:19:29 UTC  CROP  P12 P12_c01.jpg scan_box=482,1245,721,1341 size=700x281
2026-12-03 15:19:30 UTC  CROP  P14 P14_c01.jpg scan_box=619,1344,1185,1460 size=700x143
2026-12-03 15:19:30 UTC  CROP  P15 P15_c01.jpg scan_box=286,1479,670,1594 size=700x210
2026-12-03 15:19:30 UTC  CROP  P19 P19_c01.jpg scan_box=319,2147,440,2233 size=700x498
2026-12-03 15:19:30 UTC  CROP  P20 P20_c01.jpg scan_box=327,2203,551,2285 size=700x256
2026-12-03 15:19:31 UTC  CROP  P22 P22_c01.jpg scan_box=1452,2131,1569,2210 size=700x473
2026-12-03 15:19:31 UTC  CROP  X01 X01_c01.jpg scan_box=908,1228,1170,1332 size=700x278 on=G03
2026-12-03 15:19:31 UTC  CROP  X02 X02_c01.jpg scan_box=1391,1060,1647,1263 size=700x555 on=G03
2026-12-03 15:20:24 UTC  READINGS  places=13 letters=13 seen_sha256=4dfccb0076766d0bc1598eb6faafb60c2c6055cb4086bbc143ecfe62e06f23b9
2026-12-03 15:22:18 UTC  APPLY  places=13 changed=12 page_sha256=6fc5fe2da4ec4e34effbdc55bbd587094d824925de9b87d06b66ce54e167d657 answers_sha256=6900f17eb65842cc1a5e0684eddb903a4d644fe69637e52f110695b016f34a3a unknown_commands=0
2026-12-03 15:22:18 UTC  DONE  all conditions hold
```
