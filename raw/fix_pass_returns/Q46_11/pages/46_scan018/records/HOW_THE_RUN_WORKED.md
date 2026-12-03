# How the run worked: Q46_11_46_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_11_46_018

Page: cote 46, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:18 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=9
2026-12-03 15:30:37 UTC  CROP  P01 P01_c01.jpg scan_box=956,88,1450,197 size=700x154
2026-12-03 15:30:38 UTC  CROP  P02 P02_c01.jpg scan_box=271,310,548,362 size=700x131
2026-12-03 15:30:38 UTC  CROP  P03 P03_c01.jpg scan_box=1231,1173,1666,1268 size=700x153
2026-12-03 15:30:38 UTC  CROP  P03 P03_c02.jpg scan_box=374,1306,837,1444 size=700x209
2026-12-03 15:30:39 UTC  CROP  P03 P03_c03.jpg scan_box=507,580,985,713 size=700x195
2026-12-03 15:30:39 UTC  CROP  P07 P07_c01.jpg scan_box=594,1979,880,2065 size=700x210
2026-12-03 15:30:39 UTC  CROP  P08 P08_c01.jpg scan_box=670,2034,791,2098 size=700x370
2026-12-03 15:31:25 UTC  READINGS  places=5 letters=10 seen_sha256=a683df7cfcd2d197073b47291694f6ae2ebed63b1369b2e6045ef5b3f280c550
2026-12-03 15:32:39 UTC  CROP  X01 X01_c01.jpg scan_box=258,218,430,292 size=700x301 on=G01
2026-12-03 15:32:40 UTC  CROP  X03 X03_c01.jpg scan_box=875,2077,994,2136 size=700x347 on=G04
2026-12-03 15:34:30 UTC  CROP  X02 X02_c01.jpg scan_box=1378,1682,1662,1777 size=700x234 on=G03
2026-12-03 15:35:54 UTC  APPLY  places=5 changed=4 page_sha256=b8f45f3e9e6a87ff3d01774f8e6fed1d0bc395f2243b772d79c6c2f4155a80f0 answers_sha256=6528bd251bf205862ebc43057a513cb6e69c41bc5c48742eb102a0313ad63b7d unknown_commands=0
2026-12-03 15:35:55 UTC  DONE  all conditions hold
2026-12-03 15:41:27 UTC  DONE  all conditions hold
```
