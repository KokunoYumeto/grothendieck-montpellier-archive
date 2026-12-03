# How the run worked: Q64_18_64_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_18_64_039

Page: cote 64, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 17:12:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:06:00 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=11
2026-12-03 17:07:20 UTC  CROP  P01 P01_c01.jpg scan_box=1005,212,1657,422 size=700x225
2026-12-03 17:07:21 UTC  CROP  P01 P01_c02.jpg scan_box=655,606,1324,780 size=700x182
2026-12-03 17:07:21 UTC  CROP  P01 P01_c03.jpg scan_box=781,747,1402,930 size=700x206
2026-12-03 17:07:21 UTC  CROP  P01 P01_c04.jpg scan_box=996,926,1621,1239 size=700x351
2026-12-03 17:07:21 UTC  CROP  P02 P02_c01.jpg scan_box=312,1644,427,1738 size=700x572
2026-12-03 17:07:22 UTC  CROP  P04 P04_c01.jpg scan_box=585,1699,663,1775 size=700x682
2026-12-03 17:07:22 UTC  CROP  P05 P05_c01.jpg scan_box=1103,1647,1273,1720 size=700x301
2026-12-03 17:07:22 UTC  CROP  P06 P06_c01.jpg scan_box=1396,1639,1471,1715 size=691x700
2026-12-03 17:07:22 UTC  CROP  P10 P10_c01.jpg scan_box=796,1855,907,1922 size=700x423
2026-12-03 17:07:22 UTC  CROP  P11 P11_c01.jpg scan_box=562,1980,804,2210 size=700x665
2026-12-03 17:07:23 UTC  CROP  P11 P11_c02.jpg scan_box=577,2169,1095,2343 size=700x235
2026-12-03 17:07:23 UTC  CROP  P12 P12_c01.jpg scan_box=1332,510,1672,770 size=700x535
2026-12-03 17:07:23 UTC  CROP  P13 P13_c01.jpg scan_box=19,638,674,894 size=700x274
2026-12-03 17:08:55 UTC  READINGS  places=9 letters=18 seen_sha256=2937dbf70e2718445ac651e87e3765c05a2a11a1bc5638c75edb16f9937660fb
2026-12-03 17:12:48 UTC  APPLY  places=9 changed=6 page_sha256=0e9645a429b02a77e295c35c3803f1bc79bb742801e1f678739112f66c592739 answers_sha256=9374740e7d29f94b7a1adda8c3c7d93dfb3b2ab7092d1e05306e21012661e2e7 unknown_commands=0
2026-12-03 17:12:48 UTC  DONE  all conditions hold
```
