# How the run worked: P70_11_70_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_11_70_115

Page: cote 70, scan 115. Written by tools/done.py from out/progress.log, 2026-12-02 08:18:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 07:59:02 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 08:00:41 UTC  CROP  P01 P01_c01.jpg scan_box=635,176,857,253 size=700x243
2026-12-02 08:00:41 UTC  CROP  P01 P01_c02.jpg scan_box=895,159,1189,253 size=700x224
2026-12-02 08:00:41 UTC  CROP  P01 P01_c03.jpg scan_box=1192,167,1394,270 size=700x357
2026-12-02 08:00:41 UTC  CROP  P03 P03_c01.jpg scan_box=560,356,945,451 size=700x173
2026-12-02 08:00:42 UTC  CROP  P03 P03_c02.jpg scan_box=576,453,892,530 size=700x171
2026-12-02 08:00:42 UTC  CROP  P05 P05_c01.jpg scan_box=1076,459,1504,597 size=700x226
2026-12-02 08:00:42 UTC  CROP  P06 P06_c01.jpg scan_box=552,620,1105,700 size=700x101
2026-12-02 08:00:42 UTC  CROP  P07 P07_c01.jpg scan_box=565,663,908,881 size=700x445
2026-12-02 08:00:42 UTC  CROP  P07 P07_c02.jpg scan_box=1329,668,1641,760 size=700x206
2026-12-02 08:00:42 UTC  CROP  P09 P09_c01.jpg scan_box=913,921,1171,1040 size=700x323
2026-12-02 08:00:42 UTC  CROP  P09 P09_c02.jpg scan_box=1291,898,1621,1045 size=700x312
2026-12-02 08:00:43 UTC  CROP  P11 P11_c01.jpg scan_box=635,1135,813,1240 size=700x413
2026-12-02 08:00:43 UTC  CROP  P12 P12_c01.jpg scan_box=907,1119,1223,1245 size=700x279
2026-12-02 08:00:43 UTC  CROP  P13 P13_c01.jpg scan_box=523,1324,882,1452 size=700x250
2026-12-02 08:00:43 UTC  CROP  P14 P14_c01.jpg scan_box=541,1603,803,1701 size=700x262
2026-12-02 08:00:43 UTC  CROP  P14 P14_c02.jpg scan_box=942,1594,1229,1699 size=700x256
2026-12-02 08:00:43 UTC  CROP  P14 P14_c03.jpg scan_box=1390,1594,1626,1709 size=700x341
2026-12-02 08:00:43 UTC  CROP  P15 P15_c01.jpg scan_box=390,1853,714,1996 size=700x309
2026-12-02 08:00:44 UTC  CROP  P15 P15_c02.jpg scan_box=740,1838,987,1987 size=700x422
2026-12-02 08:00:44 UTC  CROP  P15 P15_c03.jpg scan_box=1051,1838,1347,1983 size=700x343
2026-12-02 08:00:44 UTC  CROP  P17 P17_c01.jpg scan_box=469,2243,785,2355 size=700x248
2026-12-02 08:00:44 UTC  CROP  P17 P17_c02.jpg scan_box=797,2224,1109,2333 size=700x245
2026-12-02 08:00:44 UTC  CROP  P17 P17_c03.jpg scan_box=1260,2222,1634,2334 size=700x210
2026-12-02 08:02:48 UTC  READINGS  places=14 letters=28 seen_sha256=734c1ea700318e81b89a29c89f6934e85b44dd083432b0d77cab5dc08a859223
2026-12-02 08:03:55 UTC  CROP  P17 P17_c04.jpg scan_box=592,2308,760,2355 size=700x196
2026-12-02 08:05:49 UTC  APPLY  places=14 changed=5 page_sha256=f1d4a341df9ae4fd2401e39574393361a60a65b0a361a98384d606831d5597aa answers_sha256=a4731d268bb8ac339633d32d234eafccb83528b3f731741dc9c466e0aa3c178c unknown_commands=0
2026-12-02 08:05:50 UTC  DONE  all conditions hold
2026-12-02 08:18:54 UTC  DONE  all conditions hold
```
