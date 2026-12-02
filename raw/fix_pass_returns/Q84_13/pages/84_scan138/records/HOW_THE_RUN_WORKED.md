# How the run worked: Q84_13_84_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_13_84_138

Page: cote 84, scan 138. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:02 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=11
2026-12-02 11:40:57 UTC  CROP  P01 P01_c01.jpg scan_box=135,32,703,176 size=700x177 on=page.jpg
2026-12-02 11:40:57 UTC  CROP  P02 P02_c01.jpg scan_box=746,32,1294,174 size=700x181
2026-12-02 11:40:57 UTC  CROP  P03 P03_c01.jpg scan_box=1173,203,1429,339 size=700x372
2026-12-02 11:40:57 UTC  CROP  P03 P03_c02.jpg scan_box=376,363,824,495 size=700x206
2026-12-02 11:40:57 UTC  CROP  P05 P05_c01.jpg scan_box=337,712,579,793 size=700x234
2026-12-02 11:40:58 UTC  CROP  P07 P07_c01.jpg scan_box=1219,740,1613,927 size=700x332 on=G02
2026-12-02 11:40:58 UTC  CROP  P08 P08_c01.jpg scan_box=727,1057,1099,1163 size=700x199
2026-12-02 11:40:58 UTC  CROP  P08 P08_c02.jpg scan_box=1336,928,1623,1071 size=700x349
2026-12-02 11:40:58 UTC  CROP  P09 P09_c01.jpg scan_box=304,1269,727,1383 size=700x189
2026-12-02 11:40:59 UTC  CROP  P10 P10_c01.jpg scan_box=1242,1230,1660,1387 size=700x263
2026-12-02 11:40:59 UTC  CROP  P11 P11_c01.jpg scan_box=472,1461,1199,1592 size=700x126
2026-12-02 11:40:59 UTC  CROP  P12 P12_c01.jpg scan_box=2215,730,2337,829 size=700x568 on=G02
2026-12-02 11:42:05 UTC  READINGS  places=10 letters=20 seen_sha256=b2293ed9ece947db376e5b87c64dc7d72d92dc64e928ee4662bdb25d8d80a3f1
2026-12-02 11:43:00 UTC  CROP  P07 P07_c02.jpg scan_box=738,789,1038,888 size=700x231 on=G02
2026-12-02 11:43:00 UTC  CROP  P10 P10_c02.jpg scan_box=1741,1213,2112,1341 size=700x242
2026-12-02 11:43:00 UTC  CROP  P11 P11_c02.jpg scan_box=1188,1452,1513,1560 size=700x233
2026-12-02 11:45:21 UTC  APPLY  places=10 changed=7 page_sha256=b75bcf1ed6c4a0166405ef8f43894eb3da6d64f8025011e55cfbb00070256989 answers_sha256=d5af08d3876d7574139ffb7c738bc6a879d1f0aae1556159b50f6e3149aa3967 unknown_commands=0
2026-12-02 11:45:21 UTC  DONE  all conditions hold
2026-12-02 12:16:24 UTC  DONE  all conditions hold
```
