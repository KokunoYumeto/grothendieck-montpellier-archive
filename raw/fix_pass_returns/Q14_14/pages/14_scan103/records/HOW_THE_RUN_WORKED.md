# How the run worked: Q14_14_14_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_14_14_103

Page: cote 14, scan 103. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:49 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=20
2026-12-02 12:45:35 UTC  CROP  P01 P01_c01.jpg scan_box=239,351,669,455 size=700x169
2026-12-02 12:45:35 UTC  CROP  P02 P02_c01.jpg scan_box=1111,368,1242,446 size=700x417
2026-12-02 12:45:35 UTC  CROP  P03 P03_c01.jpg scan_box=1161,445,1338,526 size=700x320
2026-12-02 12:45:35 UTC  CROP  P04 P04_c01.jpg scan_box=235,519,699,617 size=700x148
2026-12-02 12:45:36 UTC  CROP  P05 P05_c01.jpg scan_box=266,689,770,788 size=700x138
2026-12-02 12:45:36 UTC  CROP  P08 P08_c01.jpg scan_box=1024,866,1206,962 size=700x369
2026-12-02 12:45:36 UTC  CROP  P09 P09_c01.jpg scan_box=1231,876,1369,970 size=700x477
2026-12-02 12:45:36 UTC  CROP  P11 P11_c01.jpg scan_box=351,1129,872,1220 size=700x122
2026-12-02 12:45:36 UTC  CROP  P12 P12_c01.jpg scan_box=1002,1117,1200,1217 size=700x354
2026-12-02 12:45:37 UTC  CROP  P13 P13_c01.jpg scan_box=1233,1086,1605,1217 size=700x247 on=page.jpg
2026-12-02 12:45:37 UTC  CROP  P14 P14_c01.jpg scan_box=78,1313,237,1460 size=700x647
2026-12-02 12:45:37 UTC  CROP  P14 P14_c02.jpg scan_box=365,1303,1055,1400 size=700x98
2026-12-02 12:46:49 UTC  CROP  P15 P15_c01.jpg scan_box=780,1670,1455,1800 size=700x135
2026-12-02 12:46:51 UTC  CROP  P16 P16_c01.jpg scan_box=840,1798,1333,1900 size=700x145
2026-12-02 12:46:52 UTC  CROP  P17 P17_c01.jpg scan_box=1002,1896,1208,1976 size=700x272
2026-12-02 12:46:53 UTC  CROP  P18 P18_c01.jpg scan_box=499,2093,688,2156 size=700x233
2026-12-02 12:46:54 UTC  CROP  P19 P19_c01.jpg scan_box=915,2077,1074,2132 size=700x242
2026-12-02 12:46:54 UTC  CROP  P20 P20_c01.jpg scan_box=1565,2064,1715,2121 size=700x266
2026-12-02 12:47:42 UTC  CROP  P01 P01_c02.jpg scan_box=239,353,323,452 size=594x700
2026-12-02 12:47:43 UTC  CROP  P19 P19_c02.jpg scan_box=1020,2064,1330,2125 size=700x138
2026-12-02 12:48:42 UTC  READINGS  places=17 letters=32 seen_sha256=a9269f06eb44b052accbca5a52a15ba0bbf95ee5d67e6aedab17d32c45a19c54
2026-12-02 12:50:18 UTC  CROP  P20 P20_c02.jpg scan_box=1560,2039,1728,2128 size=700x371
2026-12-02 12:50:18 UTC  CROP  P20 P20_c03.jpg scan_box=501,2137,863,2193 size=700x108
2026-12-02 12:52:15 UTC  APPLY  places=17 changed=11 page_sha256=5d3eb00bfd657d40e1959288de3f85a3d35932994074b6822327814d63071478 answers_sha256=7a64683b3227da9a241840091d7b46acb91419d2b9426fe320b3d9c861890810 unknown_commands=0
2026-12-02 12:52:15 UTC  DONE  all conditions hold
2026-12-02 13:02:32 UTC  DONE  all conditions hold
```
