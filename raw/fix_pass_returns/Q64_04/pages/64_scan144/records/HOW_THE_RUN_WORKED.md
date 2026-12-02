# How the run worked: Q64_04_64_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_04_64_144

Page: cote 64, scan 144. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:11:24 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=21
2026-12-02 13:12:15 UTC  CROP  P03 P03_c01.jpg scan_box=664,343,872,407 size=700x215
2026-12-02 13:12:15 UTC  CROP  P05 P05_c01.jpg scan_box=1098,505,1324,610 size=700x325
2026-12-02 13:12:15 UTC  CROP  P09 P09_c01.jpg scan_box=1044,666,1235,755 size=700x326
2026-12-02 13:12:15 UTC  CROP  P10 P10_c01.jpg scan_box=600,812,836,912 size=700x297
2026-12-02 13:12:16 UTC  CROP  P12 P12_c01.jpg scan_box=645,1070,924,1142 size=700x181
2026-12-02 13:12:16 UTC  CROP  P13 P13_c01.jpg scan_box=1424,1145,1561,1284 size=690x700
2026-12-02 13:12:16 UTC  CROP  P14 P14_c01.jpg scan_box=1403,1265,1659,1352 size=700x238
2026-12-02 13:12:16 UTC  CROP  P14 P14_c02.jpg scan_box=266,1412,547,1522 size=700x274
2026-12-02 13:12:17 UTC  CROP  P16 P16_c01.jpg scan_box=574,1682,942,1808 size=700x240
2026-12-02 13:12:17 UTC  CROP  P17 P17_c01.jpg scan_box=242,1811,511,1945 size=700x349
2026-12-02 13:12:17 UTC  CROP  P19 P19_c01.jpg scan_box=1403,1803,1625,1916 size=700x356
2026-12-02 13:12:18 UTC  CROP  P20 P20_c01.jpg scan_box=1154,1892,1238,1979 size=676x700
2026-12-02 13:12:18 UTC  CROP  P21 P21_c01.jpg scan_box=1190,2048,1564,2177 size=700x241
2026-12-02 13:12:18 UTC  CROP  P22 P22_c01.jpg scan_box=9,1007,297,1340 size=605x700 on=G03
2026-12-02 13:14:07 UTC  READINGS  places=13 letters=26 seen_sha256=efd157b242bd622a187d4adea8c2b03379eccc198f2b769d5fb3403c572381ee
2026-12-02 13:15:32 UTC  CROP  P21 P21_c02.jpg scan_box=1058,2086,1168,2151 size=700x414
2026-12-02 13:15:32 UTC  CROP  X01 X01_c01.jpg scan_box=1303,1265,1389,1348 size=700x676 on=G04
2026-12-02 13:17:29 UTC  APPLY  places=13 changed=3 page_sha256=101d9ba918e40c076bf4a1f8757b760231394c8f5fad1e2bcc9fdd94a5dd30e6 answers_sha256=ac1e45f1a0ef1704d285e5f6fcfbb308ce784347d3902ae4997f9907d9788d47 unknown_commands=0
2026-12-02 13:17:30 UTC  DONE  all conditions hold
2026-12-02 13:41:12 UTC  DONE  all conditions hold
```
