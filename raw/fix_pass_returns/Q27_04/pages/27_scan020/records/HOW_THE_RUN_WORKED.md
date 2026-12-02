# How the run worked: Q27_04_27_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_04_27_020

Page: cote 27, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 7 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:14 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=8
2026-12-02 11:39:12 UTC  CROP  P01 P01_c01.jpg scan_box=165,144,388,268 size=700x389
2026-12-02 11:39:12 UTC  CROP  P02 P02_c01.jpg scan_box=237,266,383,373 size=700x513
2026-12-02 11:39:12 UTC  CROP  P02 P02_c02.jpg scan_box=529,282,827,405 size=700x289
2026-12-02 11:39:12 UTC  CROP  P03 P03_c01.jpg scan_box=489,433,643,519 size=700x391
2026-12-02 11:39:13 UTC  CROP  P03 P03_c02.jpg scan_box=672,433,842,525 size=700x379
2026-12-02 11:39:13 UTC  CROP  P04 P04_c01.jpg scan_box=740,562,932,685 size=700x448
2026-12-02 11:39:13 UTC  CROP  P04 P04_c02.jpg scan_box=1308,519,1594,687 size=700x411 on=page.jpg
2026-12-02 11:39:13 UTC  CROP  P05 P05_c01.jpg scan_box=539,729,771,831 size=700x308
2026-12-02 11:39:14 UTC  CROP  P06 P06_c01.jpg scan_box=945,875,1199,960 size=700x234 on=G02
2026-12-02 11:39:14 UTC  CROP  P07 P07_c01.jpg scan_box=556,1191,679,1325 size=643x700 on=page.jpg
2026-12-02 11:39:14 UTC  CROP  P08 P08_c01.jpg scan_box=1199,1106,1319,1185 size=700x461 on=G02
2026-12-02 11:39:14 UTC  CROP  P10 P10_c01.jpg scan_box=663,1363,1449,1470 size=700x95 on=page.jpg
2026-12-02 11:39:14 UTC  CROP  P10 P10_c02.jpg scan_box=1304,1427,1636,1569 size=700x299 on=page.jpg
2026-12-02 11:39:15 UTC  CROP  P13 P13_c01.jpg scan_box=1099,1756,1369,1825 size=700x179
2026-12-02 11:39:15 UTC  CROP  P14 P14_c01.jpg scan_box=1413,1759,1636,1827 size=700x213
2026-12-02 11:39:15 UTC  CROP  P14 P14_c02.jpg scan_box=1000,1830,1188,1895 size=700x242
2026-12-02 11:40:17 UTC  CROP  P10 P10_c03.jpg scan_box=1307,1359,1429,1435 size=700x436 on=G03
2026-12-02 11:40:58 UTC  READINGS  places=18 letters=35 seen_sha256=4c0fb1367e139a7c8cf376bfe7a8255eabca5a374c08dffcf2f5bb2be00eb7a9
2026-12-02 11:42:17 UTC  CROP  P10 P10_c04.jpg scan_box=1327,1447,1549,1535 size=700x277 on=page.jpg
2026-12-02 11:42:18 UTC  CROP  X01 X01_c01.jpg scan_box=911,1700,1148,1776 size=700x224 on=G05
2026-12-02 11:44:00 UTC  APPLY  places=18 changed=4 page_sha256=0cbe3ab0dff83b1ca52be77456487d79e8f3263abb2817873ff98a79c6604ead answers_sha256=f7551c15c39f15679e027b7463b126178b7398f39487eca0ceee475bdebbb5bd unknown_commands=0
2026-12-02 11:44:00 UTC  DONE  all conditions hold
2026-12-02 12:17:12 UTC  APPLY  places=18 changed=4 page_sha256=0cbe3ab0dff83b1ca52be77456487d79e8f3263abb2817873ff98a79c6604ead answers_sha256=8a904ca636561f6111ee046b69b72d87f2f80940e20210a9814c1d483c3a9dbc unknown_commands=0
2026-12-02 12:17:12 UTC  DONE  all conditions hold
2026-12-02 12:22:47 UTC  DONE  all conditions hold
```
