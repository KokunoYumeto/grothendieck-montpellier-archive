# How the run worked: Q157x3_54_157-3_271

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_54_157-3_271

Page: cote 157-3, scan 271. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:14:46 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-03 16:16:39 UTC  CROP  P02 P02_c01.jpg scan_box=1228,287,1391,395 size=700x464
2026-12-03 16:16:39 UTC  CROP  P03 P03_c01.jpg scan_box=513,381,825,494 size=700x254
2026-12-03 16:16:39 UTC  CROP  P05 P05_c01.jpg scan_box=567,828,690,942 size=700x649
2026-12-03 16:16:40 UTC  CROP  P05 P05_c02.jpg scan_box=788,814,908,941 size=661x700
2026-12-03 16:16:40 UTC  CROP  P05 P05_c03.jpg scan_box=1004,807,1327,910 size=700x223
2026-12-03 16:16:40 UTC  CROP  P05 P05_c04.jpg scan_box=1337,779,1590,890 size=700x307
2026-12-03 16:16:40 UTC  CROP  P07 P07_c01.jpg scan_box=810,1359,1005,1633 size=498x700
2026-12-03 16:16:40 UTC  CROP  P07 P07_c02.jpg scan_box=1123,1332,1489,1460 size=700x245
2026-12-03 16:16:41 UTC  CROP  P08 P08_c01.jpg scan_box=634,1875,708,1975 size=518x700
2026-12-03 16:16:41 UTC  CROP  P09 P09_c01.jpg scan_box=977,1827,1248,1931 size=700x269
2026-12-03 16:16:41 UTC  CROP  P11 P11_c01.jpg scan_box=685,1973,808,2061 size=700x501
2026-12-03 16:16:41 UTC  CROP  P12 P12_c01.jpg scan_box=231,2248,450,2342 size=700x300
2026-12-03 16:16:41 UTC  CROP  P13 P13_c01.jpg scan_box=533,2249,732,2329 size=700x281
2026-12-03 16:16:42 UTC  CROP  P14 P14_c01.jpg scan_box=731,2235,1001,2334 size=700x257
2026-12-03 16:18:36 UTC  READINGS  places=10 letters=10 seen_sha256=24e1749fb534601ff5ba74b05e1461f217f1ab5c1d5d0521e07f04036cde6f2c
2026-12-03 16:20:32 UTC  CROP  X01 X01_c01.jpg scan_box=1364,461,1633,572 size=700x289 on=G01
2026-12-03 16:21:31 UTC  CROP  X02 X02_c01.jpg scan_box=652,2225,798,2328 size=700x494 on=G04
2026-12-03 16:21:31 UTC  CROP  X03 X03_c01.jpg scan_box=1107,944,1197,1007 size=700x490 on=G03
2026-12-03 16:23:22 UTC  APPLY  places=10 changed=12 page_sha256=578051734726ae7775912d4dd5f27e903d7d20f4bb7ed65bf3de1cba13ba1b97 answers_sha256=f093b60e0c5e0855e7422d401d203e2f4dcf2e6e846d594cef335750ba599535 unknown_commands=0
2026-12-03 16:23:22 UTC  DONE  all conditions hold
2026-12-03 16:24:10 UTC  DONE  all conditions hold
```
