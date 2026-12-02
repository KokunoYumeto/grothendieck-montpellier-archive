# How the run worked: Q19_04_19_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_04_19_024

Page: cote 19, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:12 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=14
2026-12-02 09:05:35 UTC  CROP  P01 P01_c01.jpg scan_box=496,116,782,187 size=700x174
2026-12-02 09:05:35 UTC  CROP  P02 P02_c01.jpg scan_box=614,278,761,546 size=384x700
2026-12-02 09:05:35 UTC  CROP  P02 P02_c02.jpg scan_box=739,288,1023,488 size=700x493
2026-12-02 09:05:35 UTC  CROP  P06 P06_c01.jpg scan_box=651,651,820,724 size=700x302
2026-12-02 09:05:36 UTC  CROP  P09 P09_c01.jpg scan_box=1216,751,1444,838 size=700x267
2026-12-02 09:05:36 UTC  CROP  P10 P10_c01.jpg scan_box=1016,843,1240,930 size=700x272
2026-12-02 09:05:36 UTC  CROP  P10 P10_c02.jpg scan_box=1289,855,1531,942 size=700x252
2026-12-02 09:05:36 UTC  CROP  P11 P11_c01.jpg scan_box=810,925,1114,1035 size=700x253
2026-12-02 09:05:36 UTC  CROP  P12 P12_c01.jpg scan_box=668,1070,864,1157 size=700x311
2026-12-02 09:05:36 UTC  CROP  P12 P12_c02.jpg scan_box=1054,1071,1279,1156 size=700x264
2026-12-02 09:05:37 UTC  CROP  P13 P13_c01.jpg scan_box=585,1251,1284,1386 size=700x135
2026-12-02 09:05:37 UTC  CROP  P14 P14_c01.jpg scan_box=772,1797,1029,1926 size=700x351
2026-12-02 09:05:37 UTC  CROP  P14 P14_c02.jpg scan_box=652,1921,1023,2106 size=700x349
2026-12-02 09:06:19 UTC  READINGS  places=13 letters=26 seen_sha256=061eba98f81399c701316e2e1213e80ad15ca92f686ca6af69e09e8d9e48d2e9
2026-12-02 09:08:32 UTC  CROP  P12 P12_c03.jpg scan_box=1457,1093,1642,1176 size=700x314
2026-12-02 09:08:32 UTC  CROP  P14 P14_c03.jpg scan_box=1161,1902,1285,2006 size=700x587
2026-12-02 09:09:44 UTC  APPLY  places=13 changed=7 page_sha256=b0ad067b0c46dd265b28006cf7881eb5d02e88eb75941318e03bdeef125df10f answers_sha256=90bcf4cd7d006d5c3a700a803106ae0c49bd0466788c3f8add9e43cd32cac219 unknown_commands=0
2026-12-02 09:09:44 UTC  DONE  all conditions hold
2026-12-02 09:16:50 UTC  DONE  all conditions hold
```
