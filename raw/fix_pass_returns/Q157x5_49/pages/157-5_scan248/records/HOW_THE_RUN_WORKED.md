# How the run worked: Q157x5_49_157-5_248

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_49_157-5_248

Page: cote 157-5, scan 248. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:17 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=24
2026-12-03 15:56:41 UTC  CROP  P01 P01_c01.jpg scan_box=651,98,836,164 size=700x250
2026-12-03 15:56:42 UTC  CROP  P04 P04_c01.jpg scan_box=649,192,1245,277 size=700x100
2026-12-03 15:56:42 UTC  CROP  P05 P05_c01.jpg scan_box=516,257,950,334 size=700x124
2026-12-03 15:56:42 UTC  CROP  P10 P10_c01.jpg scan_box=645,583,754,821 size=321x700
2026-12-03 15:56:42 UTC  CROP  P10 P10_c02.jpg scan_box=282,691,362,769 size=700x682
2026-12-03 15:56:42 UTC  CROP  P11 P11_c01.jpg scan_box=1100,820,1387,918 size=700x239
2026-12-03 15:56:43 UTC  CROP  P16 P16_c01.jpg scan_box=1164,1060,1483,1239 size=700x393
2026-12-03 15:56:43 UTC  CROP  P19 P19_c01.jpg scan_box=550,1505,681,1604 size=700x529
2026-12-03 15:56:43 UTC  CROP  P20 P20_c01.jpg scan_box=755,1593,850,1665 size=700x531
2026-12-03 15:56:43 UTC  CROP  P21 P21_c01.jpg scan_box=248,1719,346,1813 size=700x671
2026-12-03 15:56:43 UTC  CROP  P21 P21_c02.jpg scan_box=657,1656,917,1762 size=700x285
2026-12-03 15:56:44 UTC  CROP  P22 P22_c01.jpg scan_box=855,1751,1195,1836 size=700x175
2026-12-03 15:56:44 UTC  CROP  P23 P23_c01.jpg scan_box=580,1829,1099,1939 size=700x148 on=G05
2026-12-03 15:56:44 UTC  CROP  P24 P24_c01.jpg scan_box=1247,1889,1593,1976 size=700x176 on=G05
2026-12-03 15:56:44 UTC  CROP  P24 P24_c02.jpg scan_box=1417,2103,1624,2217 size=700x386 on=G05
2026-12-03 15:58:26 UTC  READINGS  places=12 letters=12 seen_sha256=f60c38d708fc3c5f323de4ca4c143025fc3ec4e11201592999ea8fb42af7d917
2026-12-03 16:00:23 UTC  CROP  P21 P21_c03.jpg scan_box=1084,1636,1226,1738 size=700x503
2026-12-03 16:00:23 UTC  CROP  P16 P16_c02.jpg scan_box=1436,1052,1625,1147 size=700x352
2026-12-03 16:02:56 UTC  APPLY  places=12 changed=9 page_sha256=116ae619ceef8d5929db304ca08d28778cac97657b930bd6d19889da90d0aa64 answers_sha256=1f5b17222d38364a59269d6ae98e6ec6de621f341bef97c267811b8a757d651f unknown_commands=0
2026-12-03 16:02:56 UTC  DONE  all conditions hold
```
