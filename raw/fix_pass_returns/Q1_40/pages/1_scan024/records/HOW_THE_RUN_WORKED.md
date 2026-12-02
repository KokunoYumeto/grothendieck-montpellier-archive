# How the run worked: Q1_40_1_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_40_1_024

Page: cote 1, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:25:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:22 UTC  PLACES  places=11 pictures=3 his=4 placed_by_map=10
2026-12-02 08:45:21 UTC  CROP  P01 P01_c01.jpg scan_box=623,55,1026,179 size=700x215
2026-12-02 08:45:21 UTC  CROP  P01 P01_c02.jpg scan_box=1133,176,1662,293 size=700x155
2026-12-02 08:45:21 UTC  CROP  P02 P02_c01.jpg scan_box=809,683,907,777 size=700x671
2026-12-02 08:45:21 UTC  CROP  P03 P03_c01.jpg scan_box=602,787,1017,870 size=700x140
2026-12-02 08:45:21 UTC  CROP  P05 P05_c01.jpg scan_box=263,863,527,955 size=700x244
2026-12-02 08:45:22 UTC  CROP  P06 P06_c01.jpg scan_box=551,867,619,950 size=573x700
2026-12-02 08:45:22 UTC  CROP  P07 P07_c01.jpg scan_box=884,1018,1735,1114 size=700x79
2026-12-02 08:45:22 UTC  CROP  P08 P08_c01.jpg scan_box=605,1061,900,1214 size=700x363
2026-12-02 08:45:22 UTC  CROP  P09 P09_c01.jpg scan_box=330,1174,602,1284 size=700x283
2026-12-02 08:45:22 UTC  CROP  P10 P10_c01.jpg scan_box=516,1240,1080,1412 size=700x213
2026-12-02 08:45:22 UTC  CROP  P10 P10_c02.jpg scan_box=1124,2268,1636,2425 size=700x215
2026-12-02 08:45:23 UTC  CROP  P11 P11_c01.jpg scan_box=59,560,373,959 size=551x700 on=page.jpg
2026-12-02 08:45:23 UTC  CROP  P12 P12_c01.jpg scan_box=55,920,415,1549 size=401x700 on=page.jpg
2026-12-02 08:46:10 UTC  CROP  P11 P11_c02.jpg scan_box=21,556,390,1074 size=499x700 on=page.jpg
2026-12-02 08:46:45 UTC  READINGS  places=11 letters=22 seen_sha256=3f805232303168348a63dc0b15d26dc25950f898dc669a14d87d7f8f9a4b537c
2026-12-02 08:49:45 UTC  APPLY  places=11 changed=5 page_sha256=abf68fcedf6bd03a7e2c486d3857c1dfa23fc887f163f380e093120e152e3e65 answers_sha256=9e6cb5daf3ba3e2898887b8dc912b5032a8fa4f94912cd5fc81e9ba1f7bcd0fa unknown_commands=0
2026-12-02 08:49:45 UTC  DONE  all conditions hold
2026-12-02 09:25:30 UTC  DONE  all conditions hold
```
