# How the run worked: Q157x5_15_157-5_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_15_157-5_079

Page: cote 157-5, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:11:37 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=15
2026-12-03 16:12:41 UTC  CROP  P03 P03_c01.jpg scan_box=1241,272,1577,351 size=700x165
2026-12-03 16:12:41 UTC  CROP  P04 P04_c01.jpg scan_box=635,659,1056,791 size=700x219
2026-12-03 16:12:41 UTC  CROP  P04 P04_c02.jpg scan_box=1058,652,1502,769 size=700x184
2026-12-03 16:12:42 UTC  CROP  P06 P06_c01.jpg scan_box=1083,882,1189,969 size=700x575
2026-12-03 16:12:42 UTC  CROP  P09 P09_c01.jpg scan_box=306,1452,430,1540 size=700x497
2026-12-03 16:12:42 UTC  CROP  P10 P10_c01.jpg scan_box=502,1772,791,1876 size=700x252
2026-12-03 16:12:42 UTC  CROP  P10 P10_c02.jpg scan_box=857,1798,1064,1925 size=700x429
2026-12-03 16:12:42 UTC  CROP  P13 P13_c01.jpg scan_box=758,2126,1049,2214 size=700x212
2026-12-03 16:12:43 UTC  CROP  P15 P15_c01.jpg scan_box=1180,2171,1436,2275 size=700x284
2026-12-03 16:12:43 UTC  CROP  X01 X01_c01.jpg scan_box=1231,1239,1391,1325 size=700x376 on=G03
2026-12-03 16:15:10 UTC  CROP  P03 P03_c02.jpg scan_box=1403,270,1571,343 size=700x304
2026-12-03 16:15:34 UTC  READINGS  places=7 letters=7 seen_sha256=596dc7feee4b010deae16f899810646681d21520972456782ff33e0bbaabff91
2026-12-03 16:20:08 UTC  CROP-REFUSED  X01 used=11 cap=11
2026-12-03 16:20:08 UTC  CROP  X02 X02_c01.jpg scan_box=266,425,576,572 size=700x332 on=G01
2026-12-03 16:22:44 UTC  APPLY  places=7 changed=8 page_sha256=672fb8b8400b276570038a023f6432fae4e3c305472ca6384ba96606c2138910 answers_sha256=f84fe46817fb6561de0e8ea19d582c8e50ce88f3ad837acd268d692766934249 unknown_commands=0
2026-12-03 16:22:44 UTC  DONE  all conditions hold
2026-12-03 16:24:06 UTC  DONE  all conditions hold
```
