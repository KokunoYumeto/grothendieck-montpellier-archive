# How the run worked: Q132_03_132_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_03_132_017

Page: cote 132, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:55:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:38 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=41
2026-12-02 09:15:29 UTC  CROP  P01 P01_c01.jpg scan_box=25,17,211,207 size=685x700
2026-12-02 09:15:30 UTC  CROP  P01 P01_c02.jpg scan_box=292,209,728,308 size=700x159
2026-12-02 09:15:30 UTC  CROP  P01 P01_c03.jpg scan_box=1234,114,1592,312 size=700x387
2026-12-02 09:15:30 UTC  CROP  P02 P02_c01.jpg scan_box=842,329,1009,450 size=700x507
2026-12-02 09:15:30 UTC  CROP  P03 P03_c01.jpg scan_box=1134,407,1670,508 size=700x132
2026-12-02 09:15:30 UTC  CROP  P11 P11_c01.jpg scan_box=318,810,847,882 size=700x95
2026-12-02 09:15:30 UTC  CROP  P11 P11_c02.jpg scan_box=825,806,1300,888 size=700x121
2026-12-02 09:15:30 UTC  CROP  P11 P11_c03.jpg scan_box=1279,808,1664,943 size=700x245
2026-12-02 09:15:31 UTC  CROP  P17 P17_c01.jpg scan_box=1154,1169,1329,1252 size=700x332
2026-12-02 09:15:31 UTC  CROP  P21 P21_c01.jpg scan_box=1189,1410,1343,1490 size=700x364
2026-12-02 09:16:06 UTC  CROP  P24 P24_c01.jpg scan_box=703,1595,790,1671 size=700x611
2026-12-02 09:16:06 UTC  CROP  P26 P26_c01.jpg scan_box=1342,1589,1521,1694 size=700x411
2026-12-02 09:16:06 UTC  CROP  P30 P30_c01.jpg scan_box=690,1784,923,1871 size=700x261
2026-12-02 09:16:07 UTC  CROP  P32 P32_c01.jpg scan_box=1412,1848,1590,1934 size=700x338
2026-12-02 09:16:07 UTC  CROP  P34 P34_c01.jpg scan_box=660,1923,783,2013 size=700x512
2026-12-02 09:16:07 UTC  CROP  P36 P36_c01.jpg scan_box=355,2026,476,2099 size=700x422
2026-12-02 09:16:07 UTC  CROP  P38 P38_c01.jpg scan_box=722,2104,965,2202 size=700x282 on=G06
2026-12-02 09:16:07 UTC  CROP  P39 P39_c01.jpg scan_box=221,2192,314,2273 size=700x610
2026-12-02 09:16:07 UTC  CROP  P40 P40_c01.jpg scan_box=896,2187,1150,2268 size=700x223
2026-12-02 09:16:07 UTC  CROP  P41 P41_c01.jpg scan_box=1132,2250,1282,2319 size=700x322
2026-12-02 09:17:49 UTC  READINGS  places=20 letters=40 seen_sha256=a7a52c26cefd2b7edea53dbf9a11c699526fa04205f26e0325d489389178d643
2026-12-02 09:19:38 UTC  CROP  P03 P03_c02.jpg scan_box=1236,422,1659,488 size=700x109
2026-12-02 09:19:38 UTC  CROP  P11 P11_c04.jpg scan_box=1041,828,1257,889 size=700x198
2026-12-02 09:19:39 UTC  CROP  P42 P42_c01.jpg scan_box=1383,871,1641,948 size=700x209 on=G03
2026-12-02 09:22:47 UTC  APPLY  places=20 changed=8 page_sha256=143a5c43f026dba90f60f4078e8e7bbe21d2fa45ac2c75ff2917ec4c4382afc1 answers_sha256=acd244812f6a81d1c7c9fb6696ad4229a406518e650d545aacfb8b87f1670f1a unknown_commands=0
2026-12-02 09:22:47 UTC  DONE  all conditions hold
2026-12-02 09:53:47 UTC  DONE  all conditions hold
2026-12-02 09:55:45 UTC  DONE  all conditions hold
```
