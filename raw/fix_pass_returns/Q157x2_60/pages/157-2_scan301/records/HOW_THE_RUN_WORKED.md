# How the run worked: Q157x2_60_157-2_301

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_60_157-2_301

Page: cote 157-2, scan 301. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:26 UTC.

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
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:49 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=22
2026-12-03 15:58:15 UTC  CROP  P01 P01_c01.jpg scan_box=247,175,364,251 size=700x455
2026-12-03 15:58:16 UTC  CROP  P03 P03_c01.jpg scan_box=1523,150,1646,214 size=700x364
2026-12-03 15:58:16 UTC  CROP  P05 P05_c01.jpg scan_box=946,312,1131,401 size=700x337
2026-12-03 15:58:16 UTC  CROP  P05 P05_c02.jpg scan_box=1145,302,1396,396 size=700x262
2026-12-03 15:58:16 UTC  CROP  P06 P06_c01.jpg scan_box=987,392,1136,482 size=700x423
2026-12-03 15:58:17 UTC  CROP  P07 P07_c01.jpg scan_box=260,511,491,597 size=700x261
2026-12-03 15:58:17 UTC  CROP  P10 P10_c01.jpg scan_box=405,715,505,781 size=700x462
2026-12-03 15:58:17 UTC  CROP  P12 P12_c01.jpg scan_box=685,786,743,838 size=700x628
2026-12-03 15:58:17 UTC  CROP  P13 P13_c01.jpg scan_box=1005,843,1101,904 size=700x445
2026-12-03 15:58:18 UTC  CROP  P14 P14_c01.jpg scan_box=974,918,1337,996 size=700x150
2026-12-03 15:58:18 UTC  CROP  P15 P15_c01.jpg scan_box=972,1150,1149,1258 size=700x427
2026-12-03 15:58:18 UTC  CROP  P16 P16_c01.jpg scan_box=543,1328,759,1515 size=700x606
2026-12-03 15:58:18 UTC  CROP  P16 P16_c02.jpg scan_box=791,1291,1206,1463 size=700x290
2026-12-03 15:58:19 UTC  CROP  P17 P17_c01.jpg scan_box=588,1591,836,1714 size=700x347
2026-12-03 15:58:19 UTC  CROP  P17 P17_c02.jpg scan_box=830,1593,1025,1697 size=700x373
2026-12-03 15:58:19 UTC  CROP  P18 P18_c01.jpg scan_box=624,1717,815,1849 size=700x484
2026-12-03 15:58:19 UTC  CROP  P18 P18_c02.jpg scan_box=821,1712,1111,1812 size=700x241
2026-12-03 16:00:09 UTC  READINGS  places=13 letters=13 seen_sha256=9aec8a78a8a27a1785c04e87ed7ddffc2d14a391d8fef61a7da1948e76bc6723
2026-12-03 16:02:06 UTC  CROP  X01 X01_c01.jpg scan_box=787,324,944,406 size=700x366 on=G01
2026-12-03 16:03:26 UTC  APPLY  places=13 changed=8 page_sha256=b924d9563c1a47bd7734a966c02a9cca6f01ed9a33d7f9dc82a9afee991a8628 answers_sha256=a9afb7d27c1849a723ca2faad67dd703af849a101d643f80904705c04a2454d9 unknown_commands=0
2026-12-03 16:03:26 UTC  DONE  all conditions hold
```
