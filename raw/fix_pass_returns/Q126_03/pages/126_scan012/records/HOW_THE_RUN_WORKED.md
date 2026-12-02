# How the run worked: Q126_03_126_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_03_126_012

Page: cote 126, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:33:36 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=32
2026-12-02 11:34:26 UTC  CROP  P02 P02_c01.jpg scan_box=1511,90,1661,158 size=700x317
2026-12-02 11:34:26 UTC  CROP  P03 P03_c01.jpg scan_box=327,168,430,231 size=700x428
2026-12-02 11:34:26 UTC  CROP  P04 P04_c01.jpg scan_box=1173,157,1622,242 size=700x133
2026-12-02 11:34:26 UTC  CROP  P06 P06_c01.jpg scan_box=906,263,1109,327 size=700x221
2026-12-02 11:34:27 UTC  CROP  P07 P07_c01.jpg scan_box=744,316,856,370 size=700x338
2026-12-02 11:34:27 UTC  CROP  P08 P08_c01.jpg scan_box=1237,316,1667,381 size=700x106
2026-12-02 11:34:27 UTC  CROP  P09 P09_c01.jpg scan_box=678,374,861,428 size=700x207
2026-12-02 11:34:27 UTC  CROP  P13 P13_c01.jpg scan_box=745,649,850,701 size=700x347
2026-12-02 11:34:27 UTC  CROP  P15 P15_c01.jpg scan_box=433,744,650,799 size=700x177
2026-12-02 11:34:27 UTC  CROP  P16 P16_c01.jpg scan_box=908,723,954,783 size=537x700
2026-12-02 11:34:27 UTC  CROP  P17 P17_c01.jpg scan_box=754,822,845,886 size=700x492
2026-12-02 11:34:28 UTC  CROP  P19 P19_c01.jpg scan_box=889,887,1156,991 size=700x273
2026-12-02 11:34:28 UTC  CROP  P25 P25_c01.jpg scan_box=1214,1556,1273,1614 size=700x688
2026-12-02 11:34:28 UTC  CROP  P27 P27_c01.jpg scan_box=580,1804,700,1899 size=700x554
2026-12-02 11:34:28 UTC  CROP  P30 P30_c01.jpg scan_box=670,1903,923,1983 size=700x221
2026-12-02 11:34:28 UTC  CROP  P31 P31_c01.jpg scan_box=1332,1975,1617,2056 size=700x199
2026-12-02 11:34:28 UTC  CROP  P32 P32_c01.jpg scan_box=103,1730,341,1950 size=700x647
2026-12-02 11:34:28 UTC  CROP  P33 P33_c01.jpg scan_box=34,277,358,836 size=406x700 on=page.jpg
2026-12-02 11:34:29 UTC  CROP  P34 P34_c01.jpg scan_box=32,662,631,979 size=700x370
2026-12-02 11:34:29 UTC  CROP  P35 P35_c01.jpg scan_box=31,899,391,1323 size=594x700
2026-12-02 11:36:28 UTC  READINGS  places=20 letters=38 seen_sha256=eec5f39a2c970ed2b418f52cca099579f9d60d4eaf2ce8667c134067dc0309b5
2026-12-02 11:37:42 UTC  CROP  P31 P31_c02.jpg scan_box=1542,1988,1654,2070 size=700x512
2026-12-02 11:39:38 UTC  APPLY  places=20 changed=9 page_sha256=0ea4fdf4806cb0a3a1df1307f61eef2a389dcf4b3523e9a8ffb7a8a52ac40ffd answers_sha256=f8e73634b1bb99430d8ee6b89484c456803c676c38f5929ee05bbfd038af701b unknown_commands=0
2026-12-02 11:39:38 UTC  DONE  all conditions hold
2026-12-02 12:01:53 UTC  DONE  all conditions hold
```
