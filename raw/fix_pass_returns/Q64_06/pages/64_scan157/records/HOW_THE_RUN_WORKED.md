# How the run worked: Q64_06_64_157

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_06_64_157

Page: cote 64, scan 157. Written by tools/done.py from out/progress.log, 2026-12-02 09:29:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:44 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=10
2026-12-02 09:17:06 UTC  CROP  P01 P01_c01.jpg scan_box=1046,403,1152,473 size=700x462
2026-12-02 09:17:06 UTC  CROP  P02 P02_c01.jpg scan_box=284,479,597,567 size=700x197
2026-12-02 09:17:06 UTC  CROP  P04 P04_c01.jpg scan_box=905,827,1041,921 size=700x484
2026-12-02 09:17:06 UTC  CROP  P06 P06_c01.jpg scan_box=932,935,1136,1030 size=700x326
2026-12-02 09:17:06 UTC  CROP  P06 P06_c02.jpg scan_box=1206,925,1581,1042 size=700x218
2026-12-02 09:17:06 UTC  CROP  P07 P07_c01.jpg scan_box=208,1025,565,1132 size=700x210
2026-12-02 09:17:07 UTC  CROP  P07 P07_c02.jpg scan_box=1155,1034,1449,1150 size=700x276
2026-12-02 09:17:07 UTC  CROP  P08 P08_c01.jpg scan_box=235,1140,465,1253 size=700x344
2026-12-02 09:18:11 UTC  READINGS  places=9 letters=18 seen_sha256=4fe5df8f418225227d607245f7cced386de585a672bf219fce5e7976e4142f4e
2026-12-02 09:18:45 UTC  CROP  P08 P08_c02.jpg scan_box=1092,1136,1172,1201 size=700x569
2026-12-02 09:18:45 UTC  CROP  X01 X01_c01.jpg scan_box=449,1403,1074,1634 size=700x259 on=page.jpg
2026-12-02 09:18:45 UTC  CROP  X02 X02_c01.jpg scan_box=67,87,625,374 size=700x360 on=page.jpg
2026-12-02 09:18:46 UTC  CROP  X03 X03_c01.jpg scan_box=1018,1328,1253,1439 size=700x331 on=page.jpg
2026-12-02 09:20:06 UTC  APPLY  places=9 changed=3 page_sha256=08cd9b9e8a63cf009c8e9e06c81fc81b3607ae405c5a103268f31716e909246e answers_sha256=e2353704fe85389d2e88c48c5c81457c2ee877d08bdd313bef8edf88c43aa862 unknown_commands=0
2026-12-02 09:20:06 UTC  DONE  all conditions hold
2026-12-02 09:29:43 UTC  DONE  all conditions hold
```
