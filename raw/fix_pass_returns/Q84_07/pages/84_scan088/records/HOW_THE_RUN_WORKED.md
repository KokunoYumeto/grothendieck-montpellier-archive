# How the run worked: Q84_07_84_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_07_84_088

Page: cote 84, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:43 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=12
2026-12-02 12:24:45 UTC  CROP  P01 P01_c01.jpg scan_box=779,42,873,144 size=645x700
2026-12-02 12:24:46 UTC  CROP  P03 P03_c01.jpg scan_box=652,150,951,243 size=700x218
2026-12-02 12:24:46 UTC  CROP  P04 P04_c01.jpg scan_box=744,449,1047,539 size=700x208
2026-12-02 12:24:46 UTC  CROP  P04 P04_c02.jpg scan_box=1057,362,1216,442 size=700x352
2026-12-02 12:24:47 UTC  CROP  P05 P05_c01.jpg scan_box=727,760,847,833 size=700x426
2026-12-02 12:24:47 UTC  CROP  P05 P05_c02.jpg scan_box=1101,709,1179,824 size=475x700
2026-12-02 12:24:47 UTC  CROP  P07 P07_c01.jpg scan_box=798,1209,903,1288 size=700x527
2026-12-02 12:24:47 UTC  CROP  P08 P08_c01.jpg scan_box=613,1326,829,1431 size=700x340
2026-12-02 12:24:48 UTC  CROP  P08 P08_c02.jpg scan_box=1410,1398,1667,1482 size=700x229
2026-12-02 12:24:48 UTC  CROP  P09 P09_c01.jpg scan_box=651,1493,820,1609 size=700x480
2026-12-02 12:24:48 UTC  CROP  P10 P10_c01.jpg scan_box=971,1615,1199,1800 size=700x568
2026-12-02 12:24:48 UTC  CROP  P10 P10_c02.jpg scan_box=661,1672,776,1879 size=389x700
2026-12-02 12:24:49 UTC  CROP  P11 P11_c01.jpg scan_box=567,2047,662,2137 size=700x663
2026-12-02 12:24:49 UTC  CROP  P12 P12_c01.jpg scan_box=517,2240,804,2330 size=700x220
2026-12-02 12:26:16 UTC  READINGS  places=10 letters=19 seen_sha256=bc049a384f05d0b1a58b227caa768822312b7016c6398a49471d15a6e627bf3d
2026-12-02 12:27:18 UTC  CROP  P05 P05_c03.jpg scan_box=1288,749,1607,834 size=700x187
2026-12-02 12:27:18 UTC  CROP  P10 P10_c03.jpg scan_box=1224,1871,1549,1957 size=700x185
2026-12-02 12:28:25 UTC  APPLY  places=10 changed=7 page_sha256=c6ab0e6d5ffdb095fad3e12eb7cdd29adf2539525b07ebb31183082b24d6bdd5 answers_sha256=898ecabade0ccc7517a929bac97bdaaed2737a20c2384bd4d5b3a077e3d3b22e unknown_commands=0
2026-12-02 12:28:26 UTC  DONE  all conditions hold
2026-12-02 13:00:39 UTC  DONE  all conditions hold
```
