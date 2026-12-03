# How the run worked: Q157x5a_18_157-5_618

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_18_157-5_618

Page: cote 157-5, scan 618. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:12:22 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=26
2026-12-03 17:13:30 UTC  CROP  P05 P05_c01.jpg scan_box=1351,390,1649,503 size=700x265
2026-12-03 17:13:30 UTC  CROP  P06 P06_c01.jpg scan_box=757,528,899,621 size=700x458
2026-12-03 17:13:31 UTC  CROP  P08 P08_c01.jpg scan_box=631,720,929,847 size=700x298
2026-12-03 17:13:31 UTC  CROP  P09 P09_c01.jpg scan_box=1255,702,1524,814 size=700x291
2026-12-03 17:13:31 UTC  CROP  P11 P11_c01.jpg scan_box=794,1020,881,1111 size=669x700
2026-12-03 17:13:31 UTC  CROP  P15 P15_c01.jpg scan_box=533,1363,662,1473 size=700x597
2026-12-03 17:13:31 UTC  CROP  P16 P16_c01.jpg scan_box=434,1475,891,1574 size=700x152
2026-12-03 17:13:32 UTC  CROP  P17 P17_c01.jpg scan_box=434,1537,834,1656 size=700x208
2026-12-03 17:13:32 UTC  CROP  P18 P18_c01.jpg scan_box=1435,1585,1599,1687 size=700x435
2026-12-03 17:13:32 UTC  CROP  P25 P25_c01.jpg scan_box=695,2270,882,2336 size=700x247
2026-12-03 17:13:32 UTC  CROP  P26 P26_c01.jpg scan_box=1342,2242,1511,2322 size=700x331
2026-12-03 17:14:46 UTC  CROP  X01 X01_c01.jpg scan_box=1550,74,1649,166 size=700x651 on=G01
2026-12-03 17:14:47 UTC  CROP  X02 X02_c01.jpg scan_box=391,441,509,550 size=700x647 on=G02
2026-12-03 17:15:36 UTC  READINGS  places=11 letters=11 seen_sha256=b43fc4aa30a1550a31cbb682f1935cf371832fb1fcfe6105e634c166e58e1c10
2026-12-03 17:18:27 UTC  APPLY  places=11 changed=9 page_sha256=60e7a3b315a68a45b5e8fdc06c652ab37216ad4d5392550aa86909aefaacc679 answers_sha256=70c73b434b01bc82b227db9afc0dd51704a84e3a0df8aa577c62e8ff1eb74e17 unknown_commands=0
2026-12-03 17:18:27 UTC  DONE  all conditions hold
```
