# How the run worked: Q161x4_04_161-4_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_04_161-4_023

Page: cote 161-4, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:43:48 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=21
2026-12-02 08:45:13 UTC  CROP  P02 P02_c01.jpg scan_box=592,349,1101,431 size=700x113
2026-12-02 08:45:13 UTC  CROP  P03 P03_c01.jpg scan_box=930,418,1039,476 size=700x372
2026-12-02 08:45:13 UTC  CROP  P04 P04_c01.jpg scan_box=1053,535,1245,604 size=700x252
2026-12-02 08:45:14 UTC  CROP  P05 P05_c01.jpg scan_box=449,573,686,625 size=700x154
2026-12-02 08:45:14 UTC  CROP  P06 P06_c01.jpg scan_box=547,685,664,748 size=700x377
2026-12-02 08:45:14 UTC  CROP  P07 P07_c01.jpg scan_box=1108,682,1276,752 size=700x292
2026-12-02 08:45:14 UTC  CROP  P08 P08_c01.jpg scan_box=168,746,262,791 size=700x335
2026-12-02 08:45:15 UTC  CROP  P09 P09_c01.jpg scan_box=170,887,505,953 size=700x138
2026-12-02 08:45:15 UTC  CROP  P10 P10_c01.jpg scan_box=170,983,673,1075 size=700x128
2026-12-02 08:45:15 UTC  CROP  P10 P10_c02.jpg scan_box=699,932,1044,1086 size=700x312
2026-12-02 08:45:15 UTC  CROP  P11 P11_c01.jpg scan_box=331,1109,693,1189 size=700x155
2026-12-02 08:45:16 UTC  CROP  P12 P12_c01.jpg scan_box=125,1264,610,1342 size=700x113
2026-12-02 08:45:16 UTC  CROP  P12 P12_c02.jpg scan_box=758,1258,941,1339 size=700x310
2026-12-02 08:45:16 UTC  CROP  P13 P13_c01.jpg scan_box=180,1344,386,1407 size=700x214 on=G06
2026-12-02 08:45:16 UTC  CROP  P14 P14_c01.jpg scan_box=538,1353,777,1410 size=700x167 on=G06
2026-12-02 08:45:16 UTC  CROP  P15 P15_c01.jpg scan_box=77,1388,484,1461 size=700x126
2026-12-02 08:45:17 UTC  CROP  P16 P16_c01.jpg scan_box=974,1404,1060,1453 size=700x399
2026-12-02 08:45:17 UTC  CROP  P17 P17_c01.jpg scan_box=336,1443,470,1492 size=700x256
2026-12-02 08:45:17 UTC  CROP  P18 P18_c01.jpg scan_box=859,1432,1276,1498 size=700x111
2026-12-02 08:45:17 UTC  CROP  P19 P19_c01.jpg scan_box=1270,1432,1347,1502 size=700x636
2026-12-02 08:45:17 UTC  CROP  P21 P21_c01.jpg scan_box=203,1588,527,1656 size=700x147
2026-12-02 08:45:18 UTC  CROP  P21 P21_c02.jpg scan_box=628,1575,855,1654 size=700x244
2026-12-02 08:47:05 UTC  READINGS  places=19 letters=37 seen_sha256=d35f1b447d39eea4b56b9470ac4cc69546f9e91a79f8313cc93b66b01c2bfd34
2026-12-02 08:48:30 UTC  CROP  P11 P11_c02.jpg scan_box=699,1113,981,1188 size=700x186
2026-12-02 08:50:13 UTC  APPLY  places=19 changed=10 page_sha256=b06e269d73969ca96f8eb655f3c41149ae09fd23223ff195486722ef45d5c08a answers_sha256=6af1ede939c6dc3fe700faba3a8d8816991ecebccd15f6d092163f0997abdb9f unknown_commands=0
2026-12-02 08:50:13 UTC  DONE  all conditions hold
2026-12-02 09:01:40 UTC  DONE  all conditions hold
```
