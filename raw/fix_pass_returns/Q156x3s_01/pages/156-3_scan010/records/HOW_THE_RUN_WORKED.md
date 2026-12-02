# How the run worked: Q156x3s_01_156-3_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_01_156-3_010

Page: cote 156-3, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:00:57 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=7
2026-12-02 16:01:53 UTC  CROP  P01 P01_c01.jpg scan_box=346,503,583,647 size=700x425
2026-12-02 16:01:53 UTC  CROP  P02 P02_c01.jpg scan_box=274,991,585,1115 size=700x279
2026-12-02 16:01:54 UTC  CROP  P04 P04_c01.jpg scan_box=578,1469,718,1568 size=700x495
2026-12-02 16:01:54 UTC  CROP  P05 P05_c01.jpg scan_box=261,1560,396,1623 size=700x327
2026-12-02 16:01:54 UTC  CROP  P06 P06_c01.jpg scan_box=397,1828,852,1936 size=700x166
2026-12-02 16:01:54 UTC  CROP  P06 P06_c02.jpg scan_box=1048,1798,1308,1915 size=700x315
2026-12-02 16:01:54 UTC  CROP  P06 P06_c03.jpg scan_box=1123,1923,1473,2004 size=700x162
2026-12-02 16:01:55 UTC  CROP  P08 P08_c01.jpg scan_box=7,701,339,1348 size=359x700 on=page.jpg
2026-12-02 16:01:55 UTC  CROP  X01 X01_c01.jpg scan_box=1310,2014,1546,2116 size=700x303 on=G04
2026-12-02 16:02:21 UTC  CROP  P03 P03_c01.jpg scan_box=1388,1327,1577,1432 size=700x389 on=G03
2026-12-02 16:04:00 UTC  READINGS  places=6 letters=6 seen_sha256=4d13592eb50718234ed034ac5451b92a5d6ddbda8540744c881adad5bc783b96
2026-12-02 16:23:21 UTC  APPLY  places=6 changed=3 page_sha256=3290e91cc533230d0b6d50c9ddb0baf91f9ad229e1c96eccd0fbd031ddcdd4f5 answers_sha256=755b9a0074f68093798a6e2ff98fbc1965fef28d4582f34c178d6e94e373dca4 unknown_commands=0
2026-12-02 16:23:22 UTC  DONE  all conditions hold
2026-12-02 16:31:51 UTC  DONE  all conditions hold
```
