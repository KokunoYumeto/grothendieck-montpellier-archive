# How the run worked: Q64_23_64_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_23_64_072

Page: cote 64, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:23 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=24
2026-12-03 15:27:15 UTC  CROP  P05 P05_c01.jpg scan_box=246,441,424,587 size=700x574
2026-12-03 15:27:15 UTC  CROP  P06 P06_c01.jpg scan_box=461,476,586,601 size=700x700
2026-12-03 15:27:15 UTC  CROP  P07 P07_c01.jpg scan_box=596,481,698,566 size=700x583
2026-12-03 15:27:16 UTC  CROP  P09 P09_c01.jpg scan_box=819,523,989,661 size=700x568
2026-12-03 15:27:16 UTC  CROP  P11 P11_c01.jpg scan_box=1245,531,1650,676 size=700x251
2026-12-03 15:27:16 UTC  CROP  P13 P13_c01.jpg scan_box=414,824,659,942 size=700x337
2026-12-03 15:27:17 UTC  CROP  P17 P17_c01.jpg scan_box=552,1375,671,1500 size=666x700
2026-12-03 15:27:17 UTC  CROP  P20 P20_c01.jpg scan_box=686,1696,972,1833 size=700x335
2026-12-03 15:27:17 UTC  CROP  P20 P20_c02.jpg scan_box=959,1686,1213,1838 size=700x419
2026-12-03 15:27:17 UTC  CROP  P21 P21_c01.jpg scan_box=222,1898,503,1999 size=700x252
2026-12-03 15:27:18 UTC  CROP  P24 P24_c01.jpg scan_box=680,2258,1008,2333 size=700x160
2026-12-03 15:27:18 UTC  CROP  P25 P25_c01.jpg scan_box=23,317,543,761 size=700x598 on=G01
2026-12-03 15:29:38 UTC  READINGS  places=11 letters=22 seen_sha256=2beb761645bcecdbd24c931b64ff3bc8a20102ac56fdf35353f058d62fcefeba
2026-12-03 15:31:32 UTC  CROP  P25 P25_c02.jpg scan_box=23,317,270,506 size=700x536 on=G01
2026-12-03 15:32:33 UTC  CROP  P20 P20_c03.jpg scan_box=511,1737,675,1881 size=700x615
2026-12-03 15:34:52 UTC  APPLY  places=11 changed=6 page_sha256=54d62f4d9266f3fcd95cbd771007dd6d9f3e8d61ecf2ea6ee6353a4afdeca801 answers_sha256=6251757a716a713177c3a429d68f24ba16c7298312310f227837bce3959def89 unknown_commands=0
2026-12-03 15:34:52 UTC  DONE  all conditions hold
```
