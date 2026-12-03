# How the run worked: Q157x2_79_157-2_397

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_79_157-2_397

Page: cote 157-2, scan 397. Written by tools/done.py from out/progress.log, 2026-12-03 17:16:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:05:49 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=11
2026-12-03 17:07:02 UTC  CROP  P02 P02_c01.jpg scan_box=388,503,741,599 size=700x190
2026-12-03 17:07:02 UTC  CROP  P04 P04_c01.jpg scan_box=859,756,957,854 size=700x700
2026-12-03 17:07:02 UTC  CROP  P08 P08_c01.jpg scan_box=730,1403,931,1490 size=700x303
2026-12-03 17:07:02 UTC  CROP  P08 P08_c02.jpg scan_box=475,1526,889,1657 size=700x221
2026-12-03 17:07:03 UTC  CROP  P10 P10_c01.jpg scan_box=1409,1939,1554,2018 size=700x381
2026-12-03 17:07:03 UTC  CROP  P12 P12_c01.jpg scan_box=7,808,463,1319 size=625x700 on=page.jpg
2026-12-03 17:07:03 UTC  CROP  X01 X01_c01.jpg scan_box=986,741,1208,839 size=700x309 on=G02
2026-12-03 17:10:09 UTC  READINGS  places=5 letters=5 seen_sha256=35320f949ab8eb58b23b1e1260bd8743ce079d2cd5aa5d6eda39832d4a099b1b
2026-12-03 17:10:53 UTC  CROP  X02 X02_c01.jpg scan_box=341,1949,448,2029 size=700x523 on=G04
2026-12-03 17:16:58 UTC  APPLY  places=5 changed=6 page_sha256=45d1085f58f9b8443e662c4233688331fb8e33589750100689bd01cc70a01536 answers_sha256=da33abf9012670c8fbfab2797ee942583dba4b40a84613ad227fa44bfb1ab620 unknown_commands=0
2026-12-03 17:16:58 UTC  DONE  all conditions hold
```
