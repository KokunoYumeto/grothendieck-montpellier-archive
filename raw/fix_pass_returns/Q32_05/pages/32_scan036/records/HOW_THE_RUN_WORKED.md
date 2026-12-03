# How the run worked: Q32_05_32_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_05_32_036

Page: cote 32, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:04 UTC  PLACES  places=10 pictures=4 his=2 placed_by_map=10
2026-12-03 18:21:13 UTC  CROP  P01 P01_c01.jpg scan_box=387,215,477,333 size=534x700
2026-12-03 18:21:13 UTC  CROP  P01 P01_c02.jpg scan_box=812,192,981,357 size=700x683 on=page.jpg
2026-12-03 18:21:13 UTC  CROP  P02 P02_c01.jpg scan_box=502,451,577,613 size=324x700 on=G02
2026-12-03 18:21:13 UTC  CROP  P03 P03_c01.jpg scan_box=284,608,455,675 size=700x274
2026-12-03 18:21:13 UTC  CROP  P03 P03_c02.jpg scan_box=458,719,698,818 size=700x289 on=G03
2026-12-03 18:21:13 UTC  CROP  P04 P04_c01.jpg scan_box=779,742,845,797 size=700x583 on=G03
2026-12-03 18:21:13 UTC  CROP  P05 P05_c01.jpg scan_box=817,757,1206,1000 size=700x437 on=G03
2026-12-03 18:21:14 UTC  CROP  P05 P05_c02.jpg scan_box=1229,741,1444,824 size=700x270 on=G03
2026-12-03 18:21:14 UTC  CROP  P06 P06_c01.jpg scan_box=710,1041,937,1231 size=700x586
2026-12-03 18:21:14 UTC  CROP  P06 P06_c02.jpg scan_box=967,1041,1199,1231 size=700x573
2026-12-03 18:21:14 UTC  CROP  P07 P07_c01.jpg scan_box=854,1275,1006,1357 size=700x378
2026-12-03 18:21:14 UTC  CROP  P08 P08_c01.jpg scan_box=141,1621,717,1718 size=700x118
2026-12-03 18:21:14 UTC  CROP  P09 P09_c01.jpg scan_box=977,1568,1073,1648 size=700x583
2026-12-03 18:21:14 UTC  CROP  P10 P10_c01.jpg scan_box=87,1741,419,1844 size=700x217
2026-12-03 18:22:14 UTC  READINGS  places=10 letters=20 seen_sha256=a534deb1fa863c73a04616e31e70382524dd96ffbc510a20c24b556117b554f5
2026-12-03 18:24:19 UTC  APPLY  places=10 changed=4 page_sha256=c0b38012f3b5fd1bed6298ee970b8d003ccea3749d9fc0e319a17dffe67675ad answers_sha256=d7fbcefd65cdaba6aa6855ed6c52edd68b630704abe3c230a40dd75dca6c6594 unknown_commands=0
2026-12-03 18:24:19 UTC  DONE  all conditions hold
```
