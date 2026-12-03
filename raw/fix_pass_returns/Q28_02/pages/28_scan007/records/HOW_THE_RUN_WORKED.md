# How the run worked: Q28_02_28_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q28_02_28_007

Page: cote 28, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:44 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-03 15:19:47 UTC  CROP  P01 P01_c01.jpg scan_box=395,39,480,95 size=700x461
2026-12-03 15:19:48 UTC  CROP  P02 P02_c01.jpg scan_box=171,114,426,226 size=700x307
2026-12-03 15:19:48 UTC  CROP  P02 P02_c02.jpg scan_box=243,222,390,288 size=700x314
2026-12-03 15:19:48 UTC  CROP  P04 P04_c01.jpg scan_box=644,269,745,335 size=700x457
2026-12-03 15:19:49 UTC  CROP  P04 P04_c02.jpg scan_box=869,264,983,340 size=700x467
2026-12-03 15:19:49 UTC  CROP  P05 P05_c01.jpg scan_box=527,353,612,423 size=700x576
2026-12-03 15:19:49 UTC  CROP  P06 P06_c01.jpg scan_box=1099,591,1192,655 size=700x482
2026-12-03 15:19:49 UTC  CROP  P07 P07_c01.jpg scan_box=173,712,605,814 size=700x165
2026-12-03 15:19:50 UTC  CROP  P09 P09_c01.jpg scan_box=541,790,842,936 size=700x340
2026-12-03 15:19:50 UTC  CROP  P10 P10_c01.jpg scan_box=523,942,914,1100 size=700x283
2026-12-03 15:19:50 UTC  CROP  P11 P11_c01.jpg scan_box=231,1145,686,1281 size=700x209
2026-12-03 15:19:50 UTC  CROP  P11 P11_c02.jpg scan_box=1170,1167,1487,1258 size=700x201
2026-12-03 15:19:51 UTC  CROP  P13 P13_c01.jpg scan_box=901,1331,1282,1434 size=700x189
2026-12-03 15:19:51 UTC  CROP  P13 P13_c02.jpg scan_box=920,1418,1398,1529 size=700x163
2026-12-03 15:19:51 UTC  CROP  P16 P16_c01.jpg scan_box=330,1581,674,1673 size=700x187
2026-12-03 15:19:51 UTC  CROP  P18 P18_c01.jpg scan_box=213,1783,475,1954 size=700x457
2026-12-03 15:19:51 UTC  CROP  P19 P19_c01.jpg scan_box=677,1738,1152,1875 size=700x202
2026-12-03 15:19:52 UTC  CROP  P19 P19_c02.jpg scan_box=792,1863,1279,1970 size=700x154
2026-12-03 15:21:12 UTC  READINGS  places=13 letters=26 seen_sha256=920d66b74fa84dff59ab62c681000ced56f9d38c8e44ebb15562c43c6ddffcf5
2026-12-03 15:21:53 UTC  CROP  P10 P10_c02.jpg scan_box=965,953,1073,1015 size=700x402
2026-12-03 15:21:54 UTC  CROP  P19 P19_c03.jpg scan_box=1041,1889,1185,1964 size=700x365
2026-12-03 15:24:01 UTC  APPLY  places=13 changed=5 page_sha256=e25f6771962141a0e0fae5c310e90e2c75987df902cda6dac438dae944d99dff answers_sha256=bc8dfa38971b77843be6e12807ab974fda12fd4f5fc75984285df2d3e8f79ee0 unknown_commands=0
2026-12-03 15:24:01 UTC  DONE  all conditions hold
2026-12-03 15:45:27 UTC  APPLY  places=13 changed=5 page_sha256=4f700279a9a984433ce2e504ebcc8995477d187d5b31e271588b4691e79b3ec4 answers_sha256=fa2a2d1b987bdd7d2c12c5cc6c2ffd5736226b69f5801fdbd5d5c7500c8f5542 unknown_commands=0
2026-12-03 15:45:28 UTC  DONE  all conditions hold
2026-12-03 16:03:30 UTC  DONE  all conditions hold
```
