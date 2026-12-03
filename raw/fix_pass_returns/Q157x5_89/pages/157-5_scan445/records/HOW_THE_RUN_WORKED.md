# How the run worked: Q157x5_89_157-5_445

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_89_157-5_445

Page: cote 157-5, scan 445. Written by tools/done.py from out/progress.log, 2026-12-03 16:58:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:54:39 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=18
2026-12-03 16:55:13 UTC  CROP  P04 P04_c01.jpg scan_box=1258,273,1403,352 size=700x381
2026-12-03 16:55:13 UTC  CROP  P06 P06_c01.jpg scan_box=1267,355,1669,500 size=700x252
2026-12-03 16:55:14 UTC  CROP  P08 P08_c01.jpg scan_box=1462,802,1646,891 size=700x339
2026-12-03 16:55:14 UTC  CROP  P13 P13_c01.jpg scan_box=941,1230,1238,1404 size=700x410
2026-12-03 16:55:14 UTC  CROP  P16 P16_c01.jpg scan_box=1466,1515,1666,1617 size=700x357
2026-12-03 16:56:41 UTC  READINGS  places=5 letters=5 seen_sha256=1b6bdad78eab41ac0e1c5aff04902b4103af1d7ef126c406976589329c1f54f1
2026-12-03 16:57:31 UTC  CROP  X01 X01_c01.jpg scan_box=1212,1787,1374,1878 size=700x393 on=G04
2026-12-03 16:57:46 UTC  CROP  X01 X01_c02.jpg scan_box=1240,1749,1350,1834 size=700x541 on=G04
2026-12-03 16:58:18 UTC  APPLY  places=5 changed=5 page_sha256=ddb74fbf86cf04f12fbec13694dc539d0dc689349ec30606d5b9ece9f0e35649 answers_sha256=77017485d7d78e180cfa47fd86dd9f2abd0b6c4d608f00b0d834da40d9c14afd unknown_commands=0
2026-12-03 16:58:19 UTC  DONE  all conditions hold
```
