# How the run worked: Q64_09_64_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_09_64_116

Page: cote 64, scan 116. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:42 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=22
2026-12-02 12:54:44 UTC  CROP  P01 P01_c01.jpg scan_box=728,75,1219,234 size=700x227
2026-12-02 12:54:44 UTC  CROP  P04 P04_c01.jpg scan_box=507,471,710,675 size=697x700
2026-12-02 12:54:45 UTC  CROP  P04 P04_c02.jpg scan_box=702,466,1113,647 size=700x308
2026-12-02 12:54:45 UTC  CROP  P05 P05_c01.jpg scan_box=1243,680,1596,831 size=700x299
2026-12-02 12:54:45 UTC  CROP  P06 P06_c01.jpg scan_box=257,839,624,1001 size=700x309
2026-12-02 12:54:46 UTC  CROP  P08 P08_c01.jpg scan_box=1172,831,1444,930 size=700x255
2026-12-02 12:54:46 UTC  CROP  P09 P09_c01.jpg scan_box=1279,933,1375,1017 size=700x612
2026-12-02 12:54:46 UTC  CROP  P10 P10_c01.jpg scan_box=507,1077,809,1182 size=700x243
2026-12-02 12:54:46 UTC  CROP  P11 P11_c01.jpg scan_box=772,1250,1122,1440 size=700x380
2026-12-02 12:54:47 UTC  CROP  P12 P12_c01.jpg scan_box=1014,1381,1154,1463 size=700x410
2026-12-02 12:54:47 UTC  CROP  P16 P16_c01.jpg scan_box=248,1800,540,1886 size=700x206
2026-12-02 12:54:47 UTC  CROP  P18 P18_c01.jpg scan_box=218,2059,347,2162 size=700x559
2026-12-02 12:54:48 UTC  CROP  P18 P18_c02.jpg scan_box=675,2126,1105,2219 size=700x151
2026-12-02 12:54:48 UTC  CROP  P19 P19_c01.jpg scan_box=367,2196,537,2269 size=700x301
2026-12-02 12:54:49 UTC  CROP  P20 P20_c01.jpg scan_box=698,2175,1106,2240 size=700x112
2026-12-02 12:54:49 UTC  CROP  P21 P21_c01.jpg scan_box=1059,2236,1195,2314 size=700x401
2026-12-02 12:54:49 UTC  CROP  P22 P22_c01.jpg scan_box=1314,2189,1618,2313 size=700x286
2026-12-02 12:54:49 UTC  CROP  P23 P23_c01.jpg scan_box=7,466,435,874 size=700x667 on=page.jpg
2026-12-02 12:54:50 UTC  CROP  P24 P24_c01.jpg scan_box=3,690,403,1285 size=471x700 on=page.jpg
2026-12-02 12:54:50 UTC  CROP  P24 P24_c02.jpg scan_box=17,2052,338,2346 size=700x641 on=G04
2026-12-02 12:57:21 UTC  CROP  P23 P23_c02.jpg scan_box=18,783,324,1055 size=700x622 on=M02
2026-12-02 12:57:22 UTC  CROP  P24 P24_c03.jpg scan_box=90,2113,253,2275 size=700x696 on=G04
2026-12-02 12:57:22 UTC  CROP  P14 P14_c01.jpg scan_box=241,1652,532,1739 size=700x209
2026-12-02 12:58:58 UTC  CROP  P11 P11_c02.jpg scan_box=874,1269,945,1341 size=690x700
2026-12-02 13:00:46 UTC  READINGS  places=18 letters=36 seen_sha256=5469a301197d544ee13dbb97ee286421daef708af3d08568b5fd43dd4b733e1a
2026-12-02 13:14:27 UTC  APPLY  places=18 changed=7 page_sha256=bcc19f2d8176f24f4e6f413059d5afb3d72a9571fbfa1c8b7e23f64ca53db566 answers_sha256=21af453e05d10248fc672ee31d12e458515fb39bb9992773db09bdc805ee3699 unknown_commands=0
2026-12-02 13:14:27 UTC  DONE  all conditions hold
2026-12-02 13:15:35 UTC  DONE  all conditions hold
```
