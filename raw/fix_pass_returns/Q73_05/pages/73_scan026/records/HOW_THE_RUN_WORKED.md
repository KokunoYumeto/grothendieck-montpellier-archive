# How the run worked: Q73_05_73_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_05_73_026

Page: cote 73, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 09:27:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:43:25 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=22
2026-12-02 08:45:13 UTC  CROP  P01 P01_c01.jpg scan_box=1517,26,1648,100 size=700x395
2026-12-02 08:45:13 UTC  CROP  P02 P02_c01.jpg scan_box=678,110,799,167 size=700x330
2026-12-02 08:45:13 UTC  CROP  P02 P02_c02.jpg scan_box=1088,191,1290,239 size=700x166
2026-12-02 08:45:14 UTC  CROP  P03 P03_c01.jpg scan_box=627,397,964,520 size=700x255
2026-12-02 08:45:14 UTC  CROP  P04 P04_c01.jpg scan_box=482,499,756,589 size=700x230
2026-12-02 08:45:14 UTC  CROP  P05 P05_c01.jpg scan_box=793,526,898,582 size=700x373
2026-12-02 08:45:14 UTC  CROP  P06 P06_c01.jpg scan_box=305,576,718,693 size=700x198
2026-12-02 08:45:15 UTC  CROP  P07 P07_c01.jpg scan_box=881,557,1518,690 size=700x146
2026-12-02 08:45:15 UTC  CROP  P10 P10_c01.jpg scan_box=349,866,490,929 size=700x313
2026-12-02 08:45:15 UTC  CROP  P11 P11_c01.jpg scan_box=267,974,339,1031 size=700x554
2026-12-02 08:45:15 UTC  CROP  P12 P12_c01.jpg scan_box=571,953,1048,1023 size=700x103
2026-12-02 08:45:16 UTC  CROP  P12 P12_c02.jpg scan_box=263,1052,1369,1179 size=700x80
2026-12-02 08:45:16 UTC  CROP  P13 P13_c01.jpg scan_box=269,1165,664,1257 size=700x163
2026-12-02 08:45:16 UTC  CROP  P15 P15_c01.jpg scan_box=510,1265,622,1353 size=700x550
2026-12-02 08:45:16 UTC  CROP  P16 P16_c01.jpg scan_box=659,1278,798,1337 size=700x297
2026-12-02 08:45:17 UTC  CROP  P17 P17_c01.jpg scan_box=798,1208,1307,1321 size=700x155
2026-12-02 08:45:17 UTC  CROP  P18 P18_c01.jpg scan_box=277,1366,1122,1641 size=700x228
2026-12-02 08:45:17 UTC  CROP  P20 P20_c01.jpg scan_box=672,1667,1118,1753 size=700x135
2026-12-02 08:45:17 UTC  CROP  P21 P21_c01.jpg scan_box=1049,1774,1623,1850 size=700x93
2026-12-02 08:45:17 UTC  CROP  P21 P21_c02.jpg scan_box=603,1788,715,1839 size=700x319
2026-12-02 08:45:18 UTC  CROP  P22 P22_c01.jpg scan_box=1167,1945,1621,2040 size=700x146
2026-12-02 08:45:18 UTC  CROP  P22 P22_c02.jpg scan_box=514,1951,755,2034 size=700x241
2026-12-02 08:47:05 UTC  READINGS  places=18 letters=36 seen_sha256=4089b245ba585715306081895024faa36b37393ad9b1b47dc1054ded5695d797
2026-12-02 08:48:45 UTC  CROP  P11 P11_c02.jpg scan_box=884,955,1053,1015 size=700x249
2026-12-02 08:48:45 UTC  CROP  P11 P11_c03.jpg scan_box=1033,947,1198,1009 size=700x263
2026-12-02 08:51:38 UTC  APPLY  places=18 changed=7 page_sha256=47d56a7e0e2955238debc513e3bc73ea0e43baa9c7235cac580af7b8da64e383 answers_sha256=3c76b05a84632f368dd61cb6f4dee308201c674b801e6bd1aa7210deabd4f04f unknown_commands=0
2026-12-02 08:51:38 UTC  DONE  all conditions hold
2026-12-02 09:24:48 UTC  DONE  all conditions hold
2026-12-02 09:27:33 UTC  DONE  all conditions hold
```
