# How the run worked: Q158_01_158_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_01_158_004

Page: cote 158, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:16 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=10
2026-12-02 13:09:16 UTC  CROP  P01 P01_c01.jpg scan_box=842,245,988,357 size=700x537
2026-12-02 13:09:17 UTC  CROP  P01 P01_c02.jpg scan_box=723,472,806,541 size=700x582
2026-12-02 13:09:17 UTC  CROP  P02 P02_c01.jpg scan_box=27,602,375,958 size=684x700 on=page.jpg
2026-12-02 13:09:18 UTC  CROP  P03 P03_c01.jpg scan_box=559,612,725,713 size=700x426
2026-12-02 13:09:18 UTC  CROP  P03 P03_c02.jpg scan_box=637,676,1376,808 size=700x125
2026-12-02 13:09:19 UTC  CROP  P03 P03_c03.jpg scan_box=1048,884,1445,1033 size=700x263
2026-12-02 13:09:19 UTC  CROP  P05 P05_c01.jpg scan_box=875,1165,1157,1286 size=700x300
2026-12-02 13:09:20 UTC  CROP  P06 P06_c01.jpg scan_box=1177,1156,1662,1283 size=700x183
2026-12-02 13:09:20 UTC  CROP  P07 P07_c01.jpg scan_box=438,1257,1037,1360 size=700x120
2026-12-02 13:09:21 UTC  CROP  P09 P09_c01.jpg scan_box=592,1786,843,1904 size=700x329
2026-12-02 13:09:21 UTC  CROP  P09 P09_c02.jpg scan_box=1263,1776,1349,1897 size=498x700
2026-12-02 13:09:22 UTC  CROP  P09 P09_c03.jpg scan_box=991,1957,1100,2028 size=700x456
2026-12-02 13:09:22 UTC  CROP  P10 P10_c01.jpg scan_box=933,2205,1075,2300 size=700x468
2026-12-02 13:09:23 UTC  CROP  P10 P10_c02.jpg scan_box=1375,2165,1507,2316 size=612x700
2026-12-02 13:11:03 UTC  READINGS  places=8 letters=16 seen_sha256=20b7ff85e29ef45a6a46026158ab486f41ba3a4f37c5b0705c0287354dc704e0
2026-12-02 13:12:33 UTC  CROP  X01 X01_c01.jpg scan_box=330,1085,503,1206 size=700x490 on=G02
2026-12-02 13:13:38 UTC  APPLY  places=8 changed=5 page_sha256=df17257fc7ba574d35478a5304bb206353ac53461d3eb09b944186b1fe33daf9 answers_sha256=d87729548441b53d48f157e784f7accc4ebd3da19130581f897c7352c5984ce4 unknown_commands=0
2026-12-02 13:13:38 UTC  DONE  all conditions hold
2026-12-02 13:34:40 UTC  DONE  all conditions hold
```
