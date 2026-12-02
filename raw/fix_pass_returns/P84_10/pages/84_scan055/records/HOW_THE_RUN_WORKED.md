# How the run worked: P84_10_84_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_10_84_055

Page: cote 84, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:12:07 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=23
2026-12-02 08:14:02 UTC  CROP  P01 P01_c01.jpg scan_box=509,134,1110,216 size=700x96
2026-12-02 08:14:03 UTC  CROP  P02 P02_c01.jpg scan_box=972,206,1187,314 size=700x352
2026-12-02 08:14:03 UTC  CROP  P03 P03_c01.jpg scan_box=1290,230,1389,291 size=700x431
2026-12-02 08:14:03 UTC  CROP  P04 P04_c01.jpg scan_box=1223,159,1668,273 size=700x179
2026-12-02 08:14:03 UTC  CROP  P05 P05_c01.jpg scan_box=657,385,1185,484 size=700x131
2026-12-02 08:14:03 UTC  CROP  P06 P06_c01.jpg scan_box=901,557,1481,647 size=700x109
2026-12-02 08:14:03 UTC  CROP  P07 P07_c01.jpg scan_box=970,975,1394,1089 size=700x188
2026-12-02 08:14:04 UTC  CROP  P08 P08_c01.jpg scan_box=226,1140,345,1208 size=700x400
2026-12-02 08:14:04 UTC  CROP  P09 P09_c01.jpg scan_box=530,1097,811,1183 size=700x214
2026-12-02 08:14:04 UTC  CROP  P10 P10_c01.jpg scan_box=830,1093,1015,1169 size=700x288
2026-12-02 08:14:04 UTC  CROP  P11 P11_c01.jpg scan_box=1173,1096,1258,1159 size=700x519
2026-12-02 08:14:04 UTC  CROP  P12 P12_c01.jpg scan_box=1442,1066,1620,1154 size=700x346
2026-12-02 08:14:04 UTC  CROP  P14 P14_c01.jpg scan_box=565,1267,889,1367 size=700x216
2026-12-02 08:14:05 UTC  CROP  P17 P17_c01.jpg scan_box=1430,1783,1601,1868 size=700x348
2026-12-02 08:14:05 UTC  CROP  P18 P18_c01.jpg scan_box=907,1822,1092,1912 size=700x341
2026-12-02 08:14:05 UTC  CROP  P24 P24_c01.jpg scan_box=12,4,277,494 size=379x700 on=page.jpg
2026-12-02 08:14:05 UTC  CROP  P24 P24_c02.jpg scan_box=12,445,265,943 size=356x700 on=page.jpg
2026-12-02 08:14:05 UTC  CROP  P25 P25_c01.jpg scan_box=12,1376,433,1862 size=606x700 on=page.jpg
2026-12-02 08:14:05 UTC  CROP  P25 P25_c02.jpg scan_box=8,1773,361,2151 size=654x700 on=page.jpg
2026-12-02 08:15:20 UTC  CROP  P25 P25_c03.jpg scan_box=272,1328,586,1802 size=464x700 on=page.jpg
2026-12-02 08:17:05 UTC  READINGS  places=17 letters=34 seen_sha256=72154e1769032e8baa0e2fbdd670bf0d38e631aa46fff8125207ac680614918b
2026-12-02 08:18:54 UTC  CROP  P25 P25_c04.jpg scan_box=36,1709,457,2131 size=698x700 on=page.jpg
2026-12-02 08:20:55 UTC  CROP  X01 X01_c01.jpg scan_box=1527,147,1676,319 size=606x700 on=G01
2026-12-02 08:23:20 UTC  APPLY  places=17 changed=6 page_sha256=77340dbfa45e93c0bd8b102e92bf747408a1263bd381f663f4f62b4529f950e9 answers_sha256=352e400ad4f92a7fb577b815ab66d4d815bd87d5729456fe7669dae8b96cd0ab unknown_commands=0
2026-12-02 08:23:20 UTC  DONE  all conditions hold
2026-12-02 08:34:13 UTC  APPLY  places=17 changed=6 page_sha256=77340dbfa45e93c0bd8b102e92bf747408a1263bd381f663f4f62b4529f950e9 answers_sha256=834d9f29bbf62397277062ebc829eb072a3b6b05868834a7e7801a9fc3ffeb6f unknown_commands=0
2026-12-02 08:34:13 UTC  DONE  all conditions hold
2026-12-02 08:35:11 UTC  DONE  all conditions hold
```
