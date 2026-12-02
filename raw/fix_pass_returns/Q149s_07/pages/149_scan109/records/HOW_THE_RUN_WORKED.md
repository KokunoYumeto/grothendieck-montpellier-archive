# How the run worked: Q149s_07_149_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_07_149_109

Page: cote 149, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:54 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=14
2026-12-02 15:52:46 UTC  CROP  P05 P05_c01.jpg scan_box=545,638,750,799 size=700x550
2026-12-02 15:52:46 UTC  CROP  P05 P05_c02.jpg scan_box=1015,629,1395,776 size=700x271
2026-12-02 15:52:46 UTC  CROP  P07 P07_c01.jpg scan_box=1302,778,1611,879 size=700x229
2026-12-02 15:52:47 UTC  CROP  P08 P08_c01.jpg scan_box=1319,848,1488,1000 size=700x630
2026-12-02 15:52:47 UTC  CROP  P09 P09_c01.jpg scan_box=1524,867,1590,1000 size=347x700
2026-12-02 15:52:47 UTC  CROP  P14 P14_c01.jpg scan_box=1118,1614,1230,1687 size=700x456
2026-12-02 15:52:47 UTC  CROP  X01 X01_c01.jpg scan_box=544,1896,800,1986 size=700x246 on=G03
2026-12-02 15:52:47 UTC  CROP  X02 X02_c01.jpg scan_box=324,187,686,289 size=700x197 on=G01
2026-12-02 15:54:12 UTC  READINGS  places=6 letters=8 seen_sha256=b85997809e45fafba4e380b938928125882242b3512a79e9cf20f31d03e3ab1e
2026-12-02 15:55:35 UTC  CROP  P10 P10_c01.jpg scan_box=461,1046,560,1164 size=587x700 on=G02
2026-12-02 15:55:36 UTC  CROP  X03 X03_c01.jpg scan_box=1002,2148,1370,2272 size=700x236 on=page.jpg
2026-12-02 15:57:01 UTC  APPLY  places=6 changed=5 page_sha256=4228ae4c5ea51b7fb27808d88a95c6d8b8702f3457dd2aadc458f091b18eac26 answers_sha256=6870504f54b7833a5e65e25761298d36809b54eccadd1995428fa00ed9837810 unknown_commands=0
2026-12-02 15:57:01 UTC  DONE  all conditions hold
```
