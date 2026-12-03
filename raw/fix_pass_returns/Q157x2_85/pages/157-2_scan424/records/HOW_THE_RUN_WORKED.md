# How the run worked: Q157x2_85_157-2_424

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_85_157-2_424

Page: cote 157-2, scan 424. Written by tools/done.py from out/progress.log, 2026-12-03 18:20:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:20 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=17
2026-12-03 18:16:11 UTC  CROP  P01 P01_c01.jpg scan_box=945,51,1056,111 size=700x378
2026-12-03 18:16:11 UTC  CROP  P02 P02_c01.jpg scan_box=829,125,910,213 size=644x700
2026-12-03 18:16:11 UTC  CROP  P02 P02_c02.jpg scan_box=809,257,897,336 size=700x628
2026-12-03 18:16:12 UTC  CROP  P02 P02_c03.jpg scan_box=1185,246,1410,328 size=700x255
2026-12-03 18:16:12 UTC  CROP  P04 P04_c01.jpg scan_box=1368,423,1577,526 size=700x345
2026-12-03 18:16:12 UTC  CROP  P06 P06_c01.jpg scan_box=422,644,700,768 size=700x312
2026-12-03 18:16:12 UTC  CROP  P08 P08_c01.jpg scan_box=366,777,486,852 size=700x438
2026-12-03 18:16:12 UTC  CROP  P14 P14_c01.jpg scan_box=662,1754,1008,1847 size=700x188
2026-12-03 18:16:12 UTC  CROP  P15 P15_c01.jpg scan_box=596,1973,800,2057 size=700x288
2026-12-03 18:16:13 UTC  CROP  P16 P16_c01.jpg scan_box=1192,1915,1524,2017 size=700x215
2026-12-03 18:16:13 UTC  CROP  P17 P17_c01.jpg scan_box=1151,2124,1625,2204 size=700x118
2026-12-03 18:16:13 UTC  CROP  P17 P17_c02.jpg scan_box=1149,2205,1649,2344 size=700x195
2026-12-03 18:17:37 UTC  READINGS  places=9 letters=9 seen_sha256=0943ccc79551d7e69adddd054f4eed42714c7299a25e1e515309cc384306177b
2026-12-03 18:18:52 UTC  CROP  P15 P15_c02.jpg scan_box=794,1967,1308,2058 size=700x124
2026-12-03 18:18:52 UTC  CROP  P17 P17_c03.jpg scan_box=490,2136,660,2282 size=700x601
2026-12-03 18:19:33 UTC  CROP  X01 X01_c01.jpg scan_box=298,582,373,631 size=700x457 on=G02
2026-12-03 18:20:37 UTC  APPLY  places=9 changed=6 page_sha256=bd298adf72a0a3cecf3b9c70a2b2d5b9cc10b6d9dea4ebdb81ee19244321d921 answers_sha256=cac811e34d8c0bfab08b1701e3817d573fd248ed521f322ce108216210729d2e unknown_commands=0
2026-12-03 18:20:37 UTC  DONE  all conditions hold
```
