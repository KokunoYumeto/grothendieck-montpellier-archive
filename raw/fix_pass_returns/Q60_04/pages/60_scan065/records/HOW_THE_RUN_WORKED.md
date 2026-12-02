# How the run worked: Q60_04_60_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_04_60_065

Page: cote 60, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: P04 (none (G01 x0.90)), X02 (none (G01 x0.90)).

## The log

```
2026-12-02 13:09:05 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=16
2026-12-02 13:11:22 UTC  CROP  P01 P01_c01.jpg scan_box=784,70,1467,166 size=700x98
2026-12-02 13:11:23 UTC  CROP  P02 P02_c01.jpg scan_box=554,173,786,278 size=700x317
2026-12-02 13:11:23 UTC  CROP  P05 P05_c01.jpg scan_box=390,560,538,657 size=700x459
2026-12-02 13:11:23 UTC  CROP  P06 P06_c01.jpg scan_box=1064,555,1267,634 size=700x272
2026-12-02 13:11:23 UTC  CROP  P07 P07_c01.jpg scan_box=788,1064,1610,1158 size=700x80
2026-12-02 13:11:23 UTC  CROP  P08 P08_c01.jpg scan_box=573,1579,1004,1676 size=700x158
2026-12-02 13:11:24 UTC  CROP  P08 P08_c02.jpg scan_box=1003,1562,1316,1645 size=700x186
2026-12-02 13:11:24 UTC  CROP  P09 P09_c01.jpg scan_box=1369,1644,1531,1687 size=700x186
2026-12-02 13:11:24 UTC  CROP  P10 P10_c01.jpg scan_box=1256,1686,1363,1764 size=700x510
2026-12-02 13:11:24 UTC  CROP  P11 P11_c01.jpg scan_box=684,1806,914,1866 size=700x183
2026-12-02 13:11:24 UTC  CROP  P12 P12_c01.jpg scan_box=1261,1769,1347,1868 size=608x700
2026-12-02 13:11:25 UTC  CROP  P13 P13_c01.jpg scan_box=473,1915,544,1969 size=700x532
2026-12-02 13:11:25 UTC  CROP  P17 P17_c01.jpg scan_box=26,734,248,1286 size=282x700 on=page.jpg
2026-12-02 13:13:48 UTC  CROP  P17 P17_c02.jpg scan_box=7,1103,244,1373 size=614x700 on=page.jpg
2026-12-02 13:14:37 UTC  READINGS  places=13 letters=25 seen_sha256=4e615d8126829401be1193846bd5a7fa990d64841f92cecb149a01bd02142e67
2026-12-02 13:18:45 UTC  CROP  X01 X01_c01.jpg scan_box=1421,1876,1487,1934 size=700x615 on=G03
2026-12-02 13:21:30 UTC  APPLY  places=13 changed=12 page_sha256=6392f8c23d40767e03ddd0fe0ea7bab2be83b122d7e2bb634ef35f6e787c7577 answers_sha256=9c92389941c88d2b269f6e71c840b0bf18b5e492074ca0b7d707f68cb428f6ae unknown_commands=0
2026-12-02 13:21:31 UTC  DONE  all conditions hold
2026-12-02 13:31:30 UTC  APPLY  places=13 changed=12 page_sha256=6392f8c23d40767e03ddd0fe0ea7bab2be83b122d7e2bb634ef35f6e787c7577 answers_sha256=5a7423c627b37c37dcd7b5ae127930dd7a515c38a2ee612d2e762f034cd67108 unknown_commands=0
2026-12-02 13:31:30 UTC  DONE  all conditions hold
2026-12-02 13:34:39 UTC  DONE  all conditions hold
```
