# How the run worked: Q88_01_88_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_01_88_005

Page: cote 88, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:01 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-02 11:39:27 UTC  CROP  P01 P01_c01.jpg scan_box=443,145,883,245 size=700x159
2026-12-02 11:39:27 UTC  CROP  P01 P01_c02.jpg scan_box=643,326,1004,405 size=700x153
2026-12-02 11:39:27 UTC  CROP  P01 P01_c03.jpg scan_box=996,43,1160,124 size=700x346
2026-12-02 11:39:27 UTC  CROP  P02 P02_c01.jpg scan_box=284,435,442,502 size=700x297
2026-12-02 11:39:28 UTC  CROP  P06 P06_c01.jpg scan_box=1335,592,1520,706 size=700x431
2026-12-02 11:39:28 UTC  CROP  P09 P09_c01.jpg scan_box=537,997,793,1087 size=700x246
2026-12-02 11:39:28 UTC  CROP  P10 P10_c01.jpg scan_box=526,1111,690,1181 size=700x299
2026-12-02 11:39:28 UTC  CROP  P11 P11_c01.jpg scan_box=1143,1231,1539,1374 size=700x253
2026-12-02 11:39:28 UTC  CROP  P11 P11_c02.jpg scan_box=409,1308,792,1556 size=700x453
2026-12-02 11:39:29 UTC  CROP  P12 P12_c01.jpg scan_box=1059,1585,1300,1682 size=700x282
2026-12-02 11:39:29 UTC  CROP  P13 P13_c01.jpg scan_box=764,1923,1079,1985 size=700x138
2026-12-02 11:39:29 UTC  CROP  P14 P14_c01.jpg scan_box=545,2033,860,2117 size=700x187
2026-12-02 11:39:29 UTC  CROP  P15 P15_c01.jpg scan_box=573,2091,1139,2169 size=700x96
2026-12-02 11:39:29 UTC  CROP  P16 P16_c01.jpg scan_box=1295,2092,1639,2211 size=700x242
2026-12-02 11:39:29 UTC  CROP  P19 P19_c01.jpg scan_box=15,2222,136,2342 size=700x694 on=page.jpg
2026-12-02 11:40:29 UTC  READINGS  places=12 letters=24 seen_sha256=111fd011dd89afa656ac24ae6b90f02d5860ce450dfe598e9215352d22d4f7c7
2026-12-02 11:42:58 UTC  APPLY  places=12 changed=4 page_sha256=39de7f69d9a334a9183fe350633c22a52596f93d5e0a41f4400f7bd8376a7c88 answers_sha256=2fba7cba8bcfbeb22cc71c669d36ebb4bc451099b685fe6f2ee65cac0b4b2702 unknown_commands=0
2026-12-02 11:42:58 UTC  DONE  all conditions hold
2026-12-02 12:00:17 UTC  APPLY  places=12 changed=4 page_sha256=39de7f69d9a334a9183fe350633c22a52596f93d5e0a41f4400f7bd8376a7c88 answers_sha256=2e4999eeef99da484baa570d8450f7cb58f14a17ed695286750a40aa4e927079 unknown_commands=0
2026-12-02 12:00:17 UTC  DONE  all conditions hold
2026-12-02 12:00:52 UTC  DONE  all conditions hold
```
