# How the run worked: Q158_07_158_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_07_158_038

Page: cote 158, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:16 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=38
2026-12-02 08:55:20 UTC  CROP  P01 P01_c01.jpg scan_box=187,118,315,184 size=700x361
2026-12-02 08:55:20 UTC  CROP  P03 P03_c01.jpg scan_box=1056,98,1243,184 size=700x322
2026-12-02 08:55:20 UTC  CROP  P04 P04_c01.jpg scan_box=1282,97,1431,185 size=700x413
2026-12-02 08:55:20 UTC  CROP  P05 P05_c01.jpg scan_box=238,261,394,391 size=700x583
2026-12-02 08:55:20 UTC  CROP  P06 P06_c01.jpg scan_box=1112,346,1445,448 size=700x214
2026-12-02 08:55:20 UTC  CROP  P07 P07_c01.jpg scan_box=621,461,829,537 size=700x256
2026-12-02 08:55:21 UTC  CROP  P08 P08_c01.jpg scan_box=1005,626,1304,718 size=700x215
2026-12-02 08:55:21 UTC  CROP  P09 P09_c01.jpg scan_box=871,691,1124,787 size=700x266
2026-12-02 08:55:21 UTC  CROP  P11 P11_c01.jpg scan_box=1207,673,1404,793 size=700x426
2026-12-02 08:55:21 UTC  CROP  P12 P12_c01.jpg scan_box=228,840,408,943 size=700x401
2026-12-02 08:55:21 UTC  CROP  P13 P13_c01.jpg scan_box=997,807,1310,923 size=700x259
2026-12-02 08:55:21 UTC  CROP  P14 P14_c01.jpg scan_box=221,945,329,1038 size=700x603
2026-12-02 08:55:22 UTC  CROP  P16 P16_c01.jpg scan_box=1066,914,1194,986 size=700x394
2026-12-02 08:55:22 UTC  CROP  P17 P17_c01.jpg scan_box=244,1052,636,1137 size=700x152
2026-12-02 08:55:22 UTC  CROP  P20 P20_c01.jpg scan_box=485,1066,958,1163 size=700x144
2026-12-02 08:55:22 UTC  CROP  P21 P21_c01.jpg scan_box=1562,1095,1650,1161 size=700x525
2026-12-02 08:55:22 UTC  CROP  P22 P22_c01.jpg scan_box=825,1203,946,1287 size=700x486
2026-12-02 08:55:22 UTC  CROP  P24 P24_c01.jpg scan_box=1175,1291,1367,1450 size=700x580 on=page.jpg
2026-12-02 08:55:22 UTC  CROP  P26 P26_c01.jpg scan_box=246,1721,387,1849 size=700x635
2026-12-02 08:55:23 UTC  CROP  P27 P27_c01.jpg scan_box=462,1706,544,1791 size=675x700
2026-12-02 08:55:23 UTC  CROP  P28 P28_c01.jpg scan_box=506,1778,858,1875 size=700x193
2026-12-02 08:55:23 UTC  CROP  P28 P28_c02.jpg scan_box=891,1707,1192,1835 size=700x298
2026-12-02 08:55:23 UTC  CROP  P31 P31_c01.jpg scan_box=464,2084,800,2164 size=700x167
2026-12-02 08:55:23 UTC  CROP  P34 P34_c01.jpg scan_box=318,2159,614,2244 size=700x201
2026-12-02 08:55:23 UTC  CROP  P35 P35_c01.jpg scan_box=381,2220,530,2289 size=700x324
2026-12-02 08:55:24 UTC  CROP  P37 P37_c01.jpg scan_box=1491,2165,1610,2247 size=700x482
2026-12-02 08:55:24 UTC  CROP  P38 P38_c01.jpg scan_box=309,2263,760,2337 size=700x115
2026-12-02 08:56:56 UTC  CROP  P06 P06_c02.jpg scan_box=1325,363,1451,443 size=700x444
2026-12-02 08:56:56 UTC  CROP  P38 P38_c02.jpg scan_box=324,2271,437,2336 size=700x403
2026-12-02 08:56:56 UTC  CROP  P38 P38_c03.jpg scan_box=488,2267,569,2334 size=700x579
2026-12-02 08:57:43 UTC  READINGS  places=26 letters=52 seen_sha256=286a901c28e890787b979f68f560f79cad794978baa7790f59c7dd12b9bfa8ca
2026-12-02 09:02:09 UTC  APPLY  places=26 changed=10 page_sha256=1d824c4ec6cce76c7d3f90fd5b3b7fa33d0519de8cadda4662aff86ad8b4f13d answers_sha256=665a0144126ef9ab034f98c8c79994c2a74d308fa52de91e5815ccc1cb96f719 unknown_commands=0
2026-12-02 09:02:10 UTC  DONE  all conditions hold
2026-12-02 09:17:27 UTC  DONE  all conditions hold
```
