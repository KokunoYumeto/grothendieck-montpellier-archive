# How the run worked: Q33_07_33_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_07_33_102

Page: cote 33, scan 102. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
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
| INK | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:59 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=23
2026-12-02 12:46:05 UTC  CROP  P01 P01_c01.jpg scan_box=404,86,531,152 size=700x364
2026-12-02 12:46:05 UTC  CROP  P03 P03_c01.jpg scan_box=716,175,887,259 size=700x344
2026-12-02 12:46:06 UTC  CROP  P04 P04_c01.jpg scan_box=922,168,1124,258 size=700x312
2026-12-02 12:46:06 UTC  CROP  P06 P06_c01.jpg scan_box=562,258,734,353 size=700x387
2026-12-02 12:46:06 UTC  CROP  P07 P07_c01.jpg scan_box=1020,273,1451,349 size=700x123
2026-12-02 12:46:06 UTC  CROP  P09 P09_c01.jpg scan_box=894,548,963,600 size=700x528
2026-12-02 12:46:07 UTC  CROP  P10 P10_c01.jpg scan_box=1438,543,1655,607 size=700x206
2026-12-02 12:46:07 UTC  CROP  P15 P15_c01.jpg scan_box=625,1192,1157,1278 size=700x113
2026-12-02 12:46:07 UTC  CROP  P15 P15_c02.jpg scan_box=625,1232,922,1327 size=700x224
2026-12-02 12:46:08 UTC  CROP  P15 P15_c03.jpg scan_box=993,1225,1430,1301 size=700x122
2026-12-02 12:46:08 UTC  CROP  P16 P16_c01.jpg scan_box=1208,1266,1537,1370 size=700x221
2026-12-02 12:46:08 UTC  CROP  P20 P20_c01.jpg scan_box=775,1561,901,1635 size=700x411
2026-12-02 12:46:08 UTC  CROP  P23 P23_c01.jpg scan_box=1316,2010,1493,2106 size=700x380
2026-12-02 12:46:08 UTC  CROP  P24 P24_c01.jpg scan_box=11,1658,440,1879 size=700x361 on=page.jpg
2026-12-02 12:46:09 UTC  CROP  P11 P11_c01.jpg scan_box=1200,617,1311,676 size=700x372 on=G02
2026-12-02 12:49:08 UTC  READINGS  places=12 letters=22 seen_sha256=c4cd48d50a45d548252102d6a4c6eab3517225659581549d74e5ae91af893f4a
2026-12-02 12:51:16 UTC  CROP  X01 X01_c01.jpg scan_box=1244,632,1304,678 size=700x537 on=G02
2026-12-02 12:51:16 UTC  CROP  X02 X02_c01.jpg scan_box=392,148,443,240 size=388x700 on=G01
2026-12-02 12:53:17 UTC  APPLY  places=12 changed=8 page_sha256=73e596e312f51b6653eb18d4e68b1219516a62955a5b5e3c13d32d14b4ba1aa9 answers_sha256=b4d7568036459dfdfd7bdddc3855a67d331fcb66a8f1551447b75cdf757ba64e unknown_commands=0
2026-12-02 12:53:17 UTC  DONE  all conditions hold
2026-12-02 12:57:34 UTC  APPLY  places=12 changed=8 page_sha256=73e596e312f51b6653eb18d4e68b1219516a62955a5b5e3c13d32d14b4ba1aa9 answers_sha256=b4d7568036459dfdfd7bdddc3855a67d331fcb66a8f1551447b75cdf757ba64e unknown_commands=0
2026-12-02 12:57:35 UTC  DONE  all conditions hold
2026-12-02 13:04:28 UTC  DONE  all conditions hold
```
