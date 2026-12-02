# How the run worked: Q126_06_126_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_06_126_033

Page: cote 126, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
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
| INK | 1 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 3 |

Changed without a close-up: P24 (none (G04 x1.00)).

## The log

```
2026-12-02 11:41:45 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=24
2026-12-02 11:43:01 UTC  CROP  P01 P01_c01.jpg scan_box=340,34,1024,141 size=700x110 on=page.jpg
2026-12-02 11:43:01 UTC  CROP  P05 P05_c01.jpg scan_box=582,713,728,816 size=700x494
2026-12-02 11:43:01 UTC  CROP  P05 P05_c02.jpg scan_box=326,720,459,797 size=700x405
2026-12-02 11:43:01 UTC  CROP  P08 P08_c01.jpg scan_box=477,1077,679,1157 size=700x277
2026-12-02 11:43:01 UTC  CROP  P08 P08_c02.jpg scan_box=894,1073,1118,1180 size=700x334
2026-12-02 11:43:01 UTC  CROP  P09 P09_c01.jpg scan_box=547,1190,697,1286 size=700x448
2026-12-02 11:43:02 UTC  CROP  P09 P09_c02.jpg scan_box=792,1188,1147,1294 size=700x209
2026-12-02 11:43:02 UTC  CROP  P11 P11_c01.jpg scan_box=732,1306,872,1385 size=700x395
2026-12-02 11:43:02 UTC  CROP  P12 P12_c01.jpg scan_box=1403,1288,1536,1371 size=700x437
2026-12-02 11:43:02 UTC  CROP  P23 P23_c01.jpg scan_box=812,2074,927,2141 size=700x408
2026-12-02 11:44:20 UTC  READINGS  places=11 letters=22 seen_sha256=f906add4be92b608b18a84c0e9a59ae309ed444ca4183b738dff239b63c87d7c
2026-12-02 11:45:51 UTC  CROP  X01 X01_c01.jpg scan_box=536,208,666,281 size=700x393 on=G01
2026-12-02 11:47:20 UTC  CROP  X01 X01_c02.jpg scan_box=1501,2068,1646,2146 size=700x377 on=G04
2026-12-02 11:48:22 UTC  APPLY  places=11 changed=7 page_sha256=009bbc46d610097d832da0c845121ee09033065299cecec02af3bb16eaeabe5a answers_sha256=a917df59bcf11f005e99a3a382e8b6811ff07da12c077691d99bd0193cf6b8db unknown_commands=0
2026-12-02 11:48:22 UTC  DONE  all conditions hold
2026-12-02 12:06:01 UTC  DONE  all conditions hold
```
