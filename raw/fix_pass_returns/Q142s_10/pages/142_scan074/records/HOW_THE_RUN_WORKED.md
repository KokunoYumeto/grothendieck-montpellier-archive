# How the run worked: Q142s_10_142_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_10_142_074

Page: cote 142, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:00 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=20
2026-12-02 15:49:17 UTC  CROP  P01 P01_c01.jpg scan_box=1387,66,1528,140 size=700x367
2026-12-02 15:49:17 UTC  CROP  P02 P02_c01.jpg scan_box=603,240,1023,356 size=700x193
2026-12-02 15:49:17 UTC  CROP  P02 P02_c02.jpg scan_box=1425,223,1657,318 size=700x287
2026-12-02 15:49:18 UTC  CROP  P03 P03_c01.jpg scan_box=601,464,1065,568 size=700x157
2026-12-02 15:49:18 UTC  CROP  P03 P03_c02.jpg scan_box=1050,466,1522,566 size=700x148
2026-12-02 15:49:18 UTC  CROP  P04 P04_c01.jpg scan_box=277,758,495,851 size=700x299
2026-12-02 15:49:18 UTC  CROP  P06 P06_c01.jpg scan_box=1259,748,1630,920 size=700x325
2026-12-02 15:49:18 UTC  CROP  P08 P08_c01.jpg scan_box=274,1174,351,1266 size=586x700
2026-12-02 15:49:19 UTC  CROP  P09 P09_c01.jpg scan_box=1375,1095,1621,1183 size=700x250
2026-12-02 15:49:19 UTC  CROP  P10 P10_c01.jpg scan_box=282,1289,499,1382 size=700x300
2026-12-02 15:49:19 UTC  CROP  P11 P11_c01.jpg scan_box=777,1264,896,1333 size=700x406
2026-12-02 15:49:19 UTC  CROP  P12 P12_c01.jpg scan_box=1283,1207,1593,1313 size=700x239 on=G02
2026-12-02 15:49:19 UTC  CROP  P15 P15_c01.jpg scan_box=790,1660,1122,1773 size=700x238
2026-12-02 15:49:20 UTC  CROP  P18 P18_c01.jpg scan_box=1242,1879,1568,1966 size=700x187
2026-12-02 15:49:20 UTC  CROP  P20 P20_c01.jpg scan_box=600,2230,1044,2341 size=700x175
2026-12-02 15:49:20 UTC  CROP  P21 P21_c01.jpg scan_box=19,215,382,661 size=570x700 on=page.jpg
2026-12-02 15:49:20 UTC  CROP  P23 P23_c01.jpg scan_box=1,1616,293,2248 size=323x700 on=G03
2026-12-02 15:49:21 UTC  CROP  P23 P23_c02.jpg scan_box=81,1282,410,1844 size=410x700 on=G03
2026-12-02 15:52:41 UTC  READINGS  places=15 letters=16 seen_sha256=5e5993a1a21484029873e8a74c0baadc4531a37138a35471b0e71441d14c7225
2026-12-02 15:53:33 UTC  CROP  P23 P23_c03.jpg scan_box=157,1548,280,1700 size=566x700 on=G03
2026-12-02 15:56:54 UTC  APPLY  places=15 changed=12 page_sha256=7cde0156209b26c98a33c2de147e19c74387c21033d4751b821905e5c292db1f answers_sha256=d4c49eb78e16f8fe089053e598671a126f8e08d0161f56897cae703a4a25a98f unknown_commands=0
2026-12-02 15:56:54 UTC  DONE  all conditions hold
```
