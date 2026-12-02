# How the run worked: Q158_06_158_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_06_158_029

Page: cote 158, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 18 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:31 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-02 11:54:49 UTC  CROP  P01 P01_c01.jpg scan_box=615,140,919,304 size=700x378
2026-12-02 11:54:49 UTC  CROP  P01 P01_c02.jpg scan_box=1010,109,1384,286 size=700x331
2026-12-02 11:54:50 UTC  CROP  P02 P02_c01.jpg scan_box=724,439,850,520 size=700x450
2026-12-02 11:54:50 UTC  CROP  P03 P03_c01.jpg scan_box=306,569,645,681 size=700x231
2026-12-02 11:54:50 UTC  CROP  P04 P04_c01.jpg scan_box=1014,659,1480,785 size=700x189
2026-12-02 11:54:50 UTC  CROP  P04 P04_c02.jpg scan_box=1018,782,1510,893 size=700x158
2026-12-02 11:54:51 UTC  CROP  P04 P04_c03.jpg scan_box=1005,898,1534,1041 size=700x189 on=G03
2026-12-02 11:54:51 UTC  CROP  P05 P05_c01.jpg scan_box=661,1237,1003,1376 size=700x285
2026-12-02 11:54:51 UTC  CROP  P05 P05_c02.jpg scan_box=1117,1299,1605,1455 size=700x224
2026-12-02 11:54:51 UTC  CROP  P06 P06_c01.jpg scan_box=286,1643,514,1748 size=700x322
2026-12-02 11:54:51 UTC  CROP  P07 P07_c01.jpg scan_box=1385,1600,1618,1679 size=700x237
2026-12-02 11:54:52 UTC  CROP  P08 P08_c01.jpg scan_box=1011,2152,1598,2216 size=700x76 on=G05
2026-12-02 11:54:52 UTC  CROP  P09 P09_c01.jpg scan_box=1093,2114,1518,2165 size=700x84 on=G05
2026-12-02 11:54:52 UTC  CROP  P10 P10_c01.jpg scan_box=1126,1985,1501,2052 size=700x125
2026-12-02 11:54:52 UTC  CROP  P11 P11_c01.jpg scan_box=1203,1951,1422,2011 size=700x192
2026-12-02 11:54:52 UTC  CROP  P12 P12_c01.jpg scan_box=1145,1842,1463,1904 size=700x136
2026-12-02 11:54:53 UTC  CROP  P13 P13_c01.jpg scan_box=1122,1768,1595,1839 size=700x105
2026-12-02 11:54:53 UTC  CROP  P14 P14_c01.jpg scan_box=646,2149,860,2217 size=700x222 on=G05
2026-12-02 11:54:53 UTC  CROP  P15 P15_c01.jpg scan_box=326,1996,749,2047 size=700x84
2026-12-02 11:54:53 UTC  CROP  P16 P16_c01.jpg scan_box=227,1965,851,2020 size=700x62
2026-12-02 11:54:53 UTC  CROP  P17 P17_c01.jpg scan_box=231,1929,852,1983 size=700x61
2026-12-02 11:54:54 UTC  CROP  P18 P18_c01.jpg scan_box=756,1774,857,1842 size=700x471 on=G04
2026-12-02 11:55:59 UTC  READINGS  places=18 letters=36 seen_sha256=3118d1b1240bda81c12e7168df6a87793993af34d77f73740b824a34793344a7
2026-12-02 11:58:08 UTC  APPLY  places=18 changed=3 page_sha256=56eb9d41d238c18cbe9581d561557e7b7d732783e66b7d8f918a3d3829a34321 answers_sha256=fbc9c80e00aafcb9b03b1aa939bbfb8c26b4f8ea41ba143ced6eefc3e2e0f85a unknown_commands=0
2026-12-02 11:58:09 UTC  DONE  all conditions hold
2026-12-02 12:26:24 UTC  APPLY  places=18 changed=4 page_sha256=91ea96d7b117c85a6461eb3f1fe414d10da0463a800805959c5c928630ac8042 answers_sha256=826ce02818cf4ca00342e7d2807e59da30350291a29cfe6380cfadfa38253a4e unknown_commands=0
2026-12-02 12:26:25 UTC  DONE  all conditions hold
2026-12-02 12:35:08 UTC  DONE  all conditions hold
```
