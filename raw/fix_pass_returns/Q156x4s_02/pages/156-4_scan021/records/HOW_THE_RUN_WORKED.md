# How the run worked: Q156x4s_02_156-4_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_02_156-4_021

Page: cote 156-4, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:44 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-02 15:52:42 UTC  CROP  P01 P01_c01.jpg scan_box=274,88,450,163 size=700x298
2026-12-02 15:52:42 UTC  CROP  P04 P04_c01.jpg scan_box=579,286,993,399 size=700x191
2026-12-02 15:52:42 UTC  CROP  P05 P05_c01.jpg scan_box=1134,279,1585,386 size=700x166
2026-12-02 15:52:42 UTC  CROP  P06 P06_c01.jpg scan_box=972,394,1062,497 size=612x700
2026-12-02 15:52:43 UTC  CROP  P07 P07_c01.jpg scan_box=1087,395,1215,499 size=700x569
2026-12-02 15:52:43 UTC  CROP  P08 P08_c01.jpg scan_box=1228,483,1595,575 size=700x175
2026-12-02 15:52:43 UTC  CROP  P10 P10_c01.jpg scan_box=234,1044,415,1165 size=700x468 on=G03
2026-12-02 15:52:43 UTC  CROP  P11 P11_c01.jpg scan_box=809,1010,1253,1117 size=700x169 on=G03
2026-12-02 15:52:43 UTC  CROP  P12 P12_c01.jpg scan_box=1066,1225,1591,1352 size=700x169
2026-12-02 15:52:43 UTC  CROP  P12 P12_c02.jpg scan_box=474,1170,844,1312 size=700x269
2026-12-02 15:52:43 UTC  CROP  P12 P12_c03.jpg scan_box=1124,1344,1518,1466 size=700x217
2026-12-02 15:52:44 UTC  CROP  P14 P14_c01.jpg scan_box=442,1752,1080,1861 size=700x120
2026-12-02 15:52:44 UTC  CROP  P15 P15_c01.jpg scan_box=540,2021,963,2111 size=700x149
2026-12-02 15:53:57 UTC  CROP  P09 P09_c01.jpg scan_box=1260,890,1480,975 size=700x270
2026-12-02 15:53:57 UTC  CROP  P13 P13_c01.jpg scan_box=1325,1570,1586,1680 size=700x295
2026-12-02 15:54:33 UTC  READINGS  places=11 letters=16 seen_sha256=1a39d775ba99706e36b03d7da4587fdf2fb493e39c96998a89aff8a02dbf288a
2026-12-02 15:56:40 UTC  APPLY  places=11 changed=6 page_sha256=c75286d003f6f3918fc186525e63042b2f56a32ce308088037b8b7c40241f67c answers_sha256=132fecb304d281d7b6a71b120c5de243414c4368a7549d6a20e6e23dd65049af unknown_commands=0
2026-12-02 15:56:40 UTC  DONE  all conditions hold
```
