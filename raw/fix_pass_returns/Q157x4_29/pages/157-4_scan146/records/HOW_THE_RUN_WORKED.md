# How the run worked: Q157x4_29_157-4_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_29_157-4_146

Page: cote 157-4, scan 146. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:48 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=21
2026-12-03 15:32:31 UTC  CROP  P01 P01_c01.jpg scan_box=217,107,448,197 size=700x273
2026-12-03 15:32:31 UTC  CROP  P02 P02_c01.jpg scan_box=669,77,799,152 size=700x404
2026-12-03 15:32:31 UTC  CROP  P04 P04_c01.jpg scan_box=1499,301,1666,378 size=700x323
2026-12-03 15:32:31 UTC  CROP  P05 P05_c01.jpg scan_box=1236,367,1432,475 size=700x386
2026-12-03 15:32:32 UTC  CROP  P06 P06_c01.jpg scan_box=767,463,1033,557 size=700x247
2026-12-03 15:32:32 UTC  CROP  P07 P07_c01.jpg scan_box=1134,774,1429,870 size=700x228
2026-12-03 15:32:32 UTC  CROP  P07 P07_c02.jpg scan_box=1424,766,1677,870 size=700x288
2026-12-03 15:32:32 UTC  CROP  P08 P08_c01.jpg scan_box=298,885,713,984 size=700x167
2026-12-03 15:32:32 UTC  CROP  P10 P10_c01.jpg scan_box=246,950,837,1065 size=700x136
2026-12-03 15:32:33 UTC  CROP  P11 P11_c01.jpg scan_box=1147,1057,1283,1155 size=700x504
2026-12-03 15:32:33 UTC  CROP  P11 P11_c02.jpg scan_box=1321,1039,1663,1230 size=700x391
2026-12-03 15:32:33 UTC  CROP  P12 P12_c01.jpg scan_box=525,1313,791,1443 size=700x342
2026-12-03 15:32:33 UTC  CROP  P12 P12_c02.jpg scan_box=841,1363,1292,1569 size=700x320
2026-12-03 15:32:34 UTC  CROP  P13 P13_c01.jpg scan_box=521,1593,735,1659 size=700x216
2026-12-03 15:32:34 UTC  CROP  P14 P14_c01.jpg scan_box=576,1643,713,1712 size=700x353
2026-12-03 15:32:34 UTC  CROP  P15 P15_c01.jpg scan_box=516,1830,639,1991 size=535x700
2026-12-03 15:32:34 UTC  CROP  P15 P15_c02.jpg scan_box=1393,1756,1583,1950 size=686x700
2026-12-03 15:34:04 UTC  READINGS  places=13 letters=13 seen_sha256=8c940dd62bf203bc9857999e627d746eb2cc3ba7ed13db65b74ff32c4ed2552d
2026-12-03 15:35:21 UTC  CROP  P14 P14_c02.jpg scan_box=668,1636,789,1712 size=700x440
2026-12-03 15:36:42 UTC  APPLY  places=13 changed=11 page_sha256=9cd12d8bb7be86caf34d04a576e3720b8857fca5823e08feb2d5701602c0bc42 answers_sha256=bbb33167ace9b0c2fc63615c7674153a02af7fdbe43ee0611d8334c0ad4f9059 unknown_commands=0
2026-12-03 15:36:43 UTC  DONE  all conditions hold
2026-12-03 15:54:18 UTC  APPLY  places=13 changed=11 page_sha256=9cd12d8bb7be86caf34d04a576e3720b8857fca5823e08feb2d5701602c0bc42 answers_sha256=7c9713f0ac81492060d945d6a064ffea76646efdb558a530372e8df95fd46ded unknown_commands=0
2026-12-03 15:54:18 UTC  DONE  all conditions hold
2026-12-03 16:00:44 UTC  DONE  all conditions hold
```
