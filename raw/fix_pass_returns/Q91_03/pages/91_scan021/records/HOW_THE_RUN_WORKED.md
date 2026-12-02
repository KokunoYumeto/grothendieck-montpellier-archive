# How the run worked: Q91_03_91_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_03_91_021

Page: cote 91, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:46:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:30 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-02 12:34:38 UTC  CROP  P02 P02_c01.jpg scan_box=299,189,422,265 size=700x433
2026-12-02 12:34:38 UTC  CROP  P03 P03_c01.jpg scan_box=1484,201,1682,266 size=700x230
2026-12-02 12:34:39 UTC  CROP  P04 P04_c01.jpg scan_box=699,368,876,453 size=700x336
2026-12-02 12:34:39 UTC  CROP  P05 P05_c01.jpg scan_box=993,363,1104,457 size=700x593
2026-12-02 12:34:39 UTC  CROP  P06 P06_c01.jpg scan_box=306,482,779,580 size=700x145
2026-12-02 12:34:39 UTC  CROP  P07 P07_c01.jpg scan_box=1153,435,1349,500 size=700x232
2026-12-02 12:34:39 UTC  CROP  P08 P08_c01.jpg scan_box=915,581,1250,663 size=700x171
2026-12-02 12:34:39 UTC  CROP  P09 P09_c01.jpg scan_box=314,715,466,790 size=700x345
2026-12-02 12:34:40 UTC  CROP  P10 P10_c01.jpg scan_box=912,798,1200,868 size=700x170
2026-12-02 12:34:40 UTC  CROP  P11 P11_c01.jpg scan_box=594,984,691,1034 size=700x361
2026-12-02 12:34:40 UTC  CROP  P13 P13_c01.jpg scan_box=372,1353,893,1456 size=700x138
2026-12-02 12:34:40 UTC  CROP  P13 P13_c02.jpg scan_box=895,1356,1366,1452 size=700x143
2026-12-02 12:34:40 UTC  CROP  P15 P15_c01.jpg scan_box=1075,1560,1487,1651 size=700x155
2026-12-02 12:34:41 UTC  CROP  P16 P16_c01.jpg scan_box=781,1700,987,1799 size=700x336
2026-12-02 12:34:41 UTC  CROP  P16 P16_c02.jpg scan_box=1345,1682,1686,1792 size=700x226
2026-12-02 12:34:41 UTC  CROP  P17 P17_c01.jpg scan_box=502,1821,832,1890 size=700x146
2026-12-02 12:34:41 UTC  CROP  P18 P18_c01.jpg scan_box=1255,1811,1434,1906 size=700x372
2026-12-02 12:34:41 UTC  CROP  P19 P19_c01.jpg scan_box=845,1904,976,2011 size=700x572
2026-12-02 12:36:02 UTC  READINGS  places=16 letters=30 seen_sha256=d429f13d13b75ecf0178a5e2a1dd15c939882ffc39a613612eb1f62acccb719d
2026-12-02 12:37:37 UTC  CROP  P10 P10_c02.jpg scan_box=922,801,1041,858 size=700x335
2026-12-02 12:37:37 UTC  CROP  X01 X01_c01.jpg scan_box=1071,1571,1287,1638 size=700x217 on=G04
2026-12-02 12:38:41 UTC  APPLY  places=16 changed=10 page_sha256=3fece80978dc88ff388362f191832d6ac74a643fca882bd7f0e54ef0afcdaf89 answers_sha256=a8094d850ddd04f9a14e6f3461c50150ab8ca825885cb33150b316a6d531b479 unknown_commands=0
2026-12-02 12:38:41 UTC  DONE  all conditions hold
2026-12-02 12:46:00 UTC  DONE  all conditions hold
```
