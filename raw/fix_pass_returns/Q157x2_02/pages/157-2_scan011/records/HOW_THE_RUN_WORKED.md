# How the run worked: Q157x2_02_157-2_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_02_157-2_011

Page: cote 157-2, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 17:22:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:15:21 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=15
2026-12-03 17:16:38 UTC  CROP  P01 P01_c01.jpg scan_box=270,99,575,198 size=700x227
2026-12-03 17:16:38 UTC  CROP  P02 P02_c01.jpg scan_box=1091,255,1419,346 size=700x194
2026-12-03 17:16:38 UTC  CROP  P02 P02_c02.jpg scan_box=716,367,862,469 size=700x489
2026-12-03 17:16:38 UTC  CROP  P09 P09_c01.jpg scan_box=1052,1268,1197,1361 size=700x449
2026-12-03 17:16:39 UTC  CROP  P12 P12_c01.jpg scan_box=708,1694,840,1790 size=700x509
2026-12-03 17:16:39 UTC  CROP  P12 P12_c02.jpg scan_box=1091,1660,1212,1756 size=700x555
2026-12-03 17:16:39 UTC  CROP  P13 P13_c01.jpg scan_box=508,1821,630,1920 size=700x568
2026-12-03 17:16:39 UTC  CROP  P14 P14_c01.jpg scan_box=1261,1859,1418,1957 size=700x437 on=G04
2026-12-03 17:16:40 UTC  CROP  P15 P15_c01.jpg scan_box=564,2193,888,2303 size=700x238
2026-12-03 17:18:10 UTC  CROP  P12 P12_c03.jpg scan_box=1455,1636,1661,1743 size=700x364
2026-12-03 17:18:26 UTC  READINGS  places=7 letters=7 seen_sha256=2fed8bf11635e834bce5a2d210ebbcfcccea03364ccebac51bc5304028b09f51
2026-12-03 17:20:20 UTC  CROP-REFUSED  P14 used=10 cap=10
2026-12-03 17:21:49 UTC  APPLY  places=7 changed=5 page_sha256=5ac018d8da0b14e04dd5626055ca26b0bcf5e4515f75a8cab9bee4812f874a59 answers_sha256=6662e85e76f2f1988034ad71a2ca08adbfa0a222eb936cc646c5407f403579d5 unknown_commands=0
2026-12-03 17:21:49 UTC  DONE  all conditions hold
2026-12-03 17:22:32 UTC  DONE  all conditions hold
```
