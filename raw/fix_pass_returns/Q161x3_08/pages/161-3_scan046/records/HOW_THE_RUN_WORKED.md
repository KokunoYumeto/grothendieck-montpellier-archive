# How the run worked: Q161x3_08_161-3_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_08_161-3_046

Page: cote 161-3, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 7 |
| SKELETON | 7 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 31 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 27 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:56 UTC  PLACES  places=37 pictures=7 his=0 placed_by_map=46
2026-12-02 08:31:27 UTC  CROP  P01 P01_c01.jpg scan_box=1195,2137,1378,2210 size=700x279 on=G07
2026-12-02 08:31:27 UTC  CROP  P02 P02_c01.jpg scan_box=36,2132,241,2213 size=700x277 on=G07
2026-12-02 08:31:27 UTC  CROP  P03 P03_c01.jpg scan_box=1200,2087,1274,2144 size=700x539 on=G07
2026-12-02 08:31:27 UTC  CROP  P05 P05_c01.jpg scan_box=271,2081,540,2137 size=700x146 on=G07
2026-12-02 08:31:27 UTC  CROP  P06 P06_c01.jpg scan_box=572,1993,798,2055 size=700x192 on=G07
2026-12-02 08:31:27 UTC  CROP  P09 P09_c01.jpg scan_box=1338,1856,1392,1919 size=600x700 on=G07
2026-12-02 08:31:28 UTC  CROP  P11 P11_c01.jpg scan_box=671,1780,987,1885 size=700x233 on=G07
2026-12-02 08:31:28 UTC  CROP  P11 P11_c02.jpg scan_box=658,1737,958,1845 size=700x252 on=G06
2026-12-02 08:31:28 UTC  CROP  P12 P12_c01.jpg scan_box=854,1671,982,1731 size=700x328 on=G06
2026-12-02 08:31:28 UTC  CROP  P13 P13_c01.jpg scan_box=395,1672,575,1747 size=700x292 on=G06
2026-12-02 08:31:28 UTC  CROP  P15 P15_c01.jpg scan_box=470,1493,1043,1567 size=700x90 on=G06
2026-12-02 08:31:28 UTC  CROP  P16 P16_c01.jpg scan_box=1183,1329,1320,1400 size=700x363 on=G04
2026-12-02 08:31:28 UTC  CROP  P17 P17_c01.jpg scan_box=897,1335,1099,1398 size=700x218 on=G04
2026-12-02 08:31:29 UTC  CROP  P18 P18_c01.jpg scan_box=112,1332,197,1414 size=700x675 on=G04
2026-12-02 08:31:29 UTC  CROP  P19 P19_c01.jpg scan_box=800,1205,1308,1317 size=700x154 on=G04
2026-12-02 08:31:29 UTC  CROP  P20 P20_c01.jpg scan_box=383,1205,716,1314 size=700x229 on=G04
2026-12-02 08:31:29 UTC  CROP  P22 P22_c01.jpg scan_box=331,1084,645,1162 size=700x174 on=G04
2026-12-02 08:31:29 UTC  CROP  P25 P25_c01.jpg scan_box=947,932,1157,1013 size=700x270 on=G04
2026-12-02 08:31:29 UTC  CROP  P26 P26_c01.jpg scan_box=14,930,330,1012 size=700x182 on=G04
2026-12-02 08:31:30 UTC  CROP  P27 P27_c01.jpg scan_box=482,865,563,955 size=630x700 on=G04
2026-12-02 08:31:30 UTC  CROP  P29 P29_c01.jpg scan_box=785,836,875,901 size=700x506 on=G04
2026-12-02 08:31:30 UTC  CROP  P31 P31_c01.jpg scan_box=652,717,729,794 size=700x700 on=G03
2026-12-02 08:31:30 UTC  CROP  P32 P32_c01.jpg scan_box=117,729,557,792 size=700x100 on=G03
2026-12-02 08:31:30 UTC  CROP  P34 P34_c01.jpg scan_box=268,543,589,620 size=700x168 on=G03
2026-12-02 08:31:30 UTC  CROP  P36 P36_c01.jpg scan_box=141,465,468,540 size=700x161 on=G02
2026-12-02 08:31:30 UTC  CROP  P37 P37_c01.jpg scan_box=21,449,117,547 size=686x700 on=G02
2026-12-02 08:31:31 UTC  CROP  P38 P38_c01.jpg scan_box=538,293,838,388 size=700x222 on=G02
2026-12-02 08:31:31 UTC  CROP  P40 P40_c01.jpg scan_box=630,233,713,303 size=700x590 on=G01
2026-12-02 08:31:31 UTC  CROP  P41 P41_c01.jpg scan_box=1209,183,1459,245 size=700x174 on=G01
2026-12-02 08:31:31 UTC  CROP  P42 P42_c01.jpg scan_box=493,189,578,246 size=700x469 on=G01
2026-12-02 08:31:31 UTC  CROP  P43 P43_c01.jpg scan_box=198,178,428,233 size=700x167 on=G01
2026-12-02 08:31:31 UTC  CROP  P44 P44_c01.jpg scan_box=193,135,388,187 size=700x187 on=G01
2026-12-02 08:31:32 UTC  CROP  P45 P45_c01.jpg scan_box=1052,77,1128,144 size=700x617 on=G01
2026-12-02 08:31:32 UTC  CROP  P47 P47_c01.jpg scan_box=1393,1495,1683,1712 size=700x524 on=G06
2026-12-02 08:31:32 UTC  CROP  P48 P48_c01.jpg scan_box=23,1530,298,1648 size=700x300 on=page.jpg
2026-12-02 08:31:32 UTC  CROP  P49 P49_c01.jpg scan_box=1223,882,1671,1115 size=700x364 on=G04
2026-12-02 08:32:38 UTC  CROP  P03 P03_c02.jpg scan_box=1252,2077,1334,2141 size=700x546 on=G07
2026-12-02 08:32:39 UTC  CROP  P48 P48_c02.jpg scan_box=58,1471,369,1562 size=700x205 on=page.jpg
2026-12-02 08:33:43 UTC  READINGS  places=37 letters=74 seen_sha256=8d99331d52fbbde172e31fb72f14c83993d46eca2b4dfa1d44f959099c7e8d49
2026-12-02 08:34:56 UTC  CROP  P48 P48_c03.jpg scan_box=1221,877,1670,1114 size=700x369 on=G04
2026-12-02 08:34:56 UTC  CROP  P49 P49_c02.jpg scan_box=43,2135,550,2212 size=700x106 on=G07
2026-12-02 08:34:56 UTC  CROP  P41 P41_c02.jpg scan_box=1225,190,1345,238 size=700x280 on=G01
2026-12-02 08:37:02 UTC  APPLY  places=37 changed=8 page_sha256=5271056c347d6e9f82f376273888dc0308da898d2a0bdd6b4e6ee1c1d8db23a1 answers_sha256=95517ec66869ab566070095d58c5742e3d7e965e092948899321ed6f8ac75f25 unknown_commands=0
2026-12-02 08:37:02 UTC  DONE  all conditions hold
2026-12-02 08:59:31 UTC  DONE  all conditions hold
```
