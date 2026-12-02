# How the run worked: Q90_01_90_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_01_90_017

Page: cote 90, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 13:22:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| mine | 15 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 10 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:09:02 UTC  PLACES  places=23 pictures=8 his=0 placed_by_map=47
2026-12-02 13:10:49 UTC  CROP  P04 P04_c01.jpg scan_box=878,1781,957,1848 size=700x594 on=G07
2026-12-02 13:10:49 UTC  CROP  P05 P05_c01.jpg scan_box=763,1785,819,1843 size=676x700 on=G07
2026-12-02 13:10:50 UTC  CROP  P06 P06_c01.jpg scan_box=655,1796,762,1842 size=700x301 on=G07
2026-12-02 13:10:50 UTC  CROP  P07 P07_c01.jpg scan_box=67,1777,191,1835 size=700x327 on=G07
2026-12-02 13:10:50 UTC  CROP  P10 P10_c01.jpg scan_box=855,1620,958,1688 size=700x462 on=G06
2026-12-02 13:10:50 UTC  CROP  P14 P14_c01.jpg scan_box=640,1585,819,1629 size=700x172 on=G06
2026-12-02 13:10:50 UTC  CROP  P15 P15_c01.jpg scan_box=542,1347,914,1599 size=700x474 on=page.jpg
2026-12-02 13:10:50 UTC  CROP  P16 P16_c01.jpg scan_box=967,1320,1131,1423 size=700x440 on=G05
2026-12-02 13:10:51 UTC  CROP  P17 P17_c01.jpg scan_box=290,1312,421,1359 size=700x251 on=G05
2026-12-02 13:10:51 UTC  CROP  P19 P19_c01.jpg scan_box=654,1213,795,1260 size=700x233 on=G05
2026-12-02 13:10:51 UTC  CROP  P26 P26_c01.jpg scan_box=213,1033,382,1098 size=700x269 on=G04
2026-12-02 13:10:51 UTC  CROP  P27 P27_c01.jpg scan_box=938,995,1082,1042 size=700x228 on=G04
2026-12-02 13:10:51 UTC  CROP  P28 P28_c01.jpg scan_box=920,938,971,995 size=626x700 on=G04
2026-12-02 13:10:51 UTC  CROP  P29 P29_c01.jpg scan_box=934,886,1070,943 size=700x293 on=G04
2026-12-02 13:10:52 UTC  CROP  P30 P30_c01.jpg scan_box=515,831,666,881 size=700x232 on=G04
2026-12-02 13:10:52 UTC  CROP  P31 P31_c01.jpg scan_box=462,834,596,900 size=700x345 on=G03
2026-12-02 13:10:52 UTC  CROP  P34 P34_c01.jpg scan_box=160,776,213,828 size=700x687 on=G03
2026-12-02 13:10:52 UTC  CROP  P35 P35_c01.jpg scan_box=684,671,1001,730 size=700x130 on=G03
2026-12-02 13:10:52 UTC  CROP  P36 P36_c01.jpg scan_box=326,667,630,728 size=700x140 on=G03
2026-12-02 13:10:53 UTC  CROP  P37 P37_c01.jpg scan_box=84,663,236,716 size=700x244 on=G03
2026-12-02 13:10:53 UTC  CROP  P37 P37_c02.jpg scan_box=1140,631,1209,681 size=700x507 on=G03
2026-12-02 13:10:53 UTC  CROP  P39 P39_c01.jpg scan_box=311,619,369,671 size=700x628 on=G03
2026-12-02 13:10:53 UTC  CROP  P40 P40_c01.jpg scan_box=889,589,996,647 size=700x379 on=G03
2026-12-02 13:10:53 UTC  CROP  P45 P45_c01.jpg scan_box=502,273,634,320 size=700x249 on=G01
2026-12-02 13:12:26 UTC  CROP  P15 P15_c02.jpg scan_box=561,1499,680,1592 size=700x547 on=page.jpg
2026-12-02 13:12:27 UTC  CROP  P48 P48_c01.jpg scan_box=1192,477,1644,710 size=700x361 on=page.jpg
2026-12-02 13:12:27 UTC  CROP  X01 X01_c01.jpg scan_box=428,350,499,400 size=700x493 on=G01
2026-12-02 13:12:27 UTC  CROP  X02 X02_c01.jpg scan_box=645,306,740,361 size=700x405 on=G01
2026-12-02 13:14:02 UTC  READINGS  places=23 letters=23 seen_sha256=3d57cd6a3a4b86fc5635d5b5df9740dfc224cddaa056a92994d627f656f47043
2026-12-02 13:16:45 UTC  CROP  P15 P15_c03.jpg scan_box=733,1351,891,1427 size=700x337 on=page.jpg
2026-12-02 13:16:45 UTC  CROP  P22 P22_c01.jpg scan_box=698,1086,1185,1156 size=700x101 on=G05
2026-12-02 13:19:43 UTC  APPLY  places=23 changed=18 page_sha256=a8725aef4364236f309e102da8199f4e1cf08f477de473353a2944b6525e2bde answers_sha256=db947fd1697c0bf58bf8e3b12afd216f90d565393b957320dc30667671263575 unknown_commands=0
2026-12-02 13:19:43 UTC  DONE  all conditions hold
2026-12-02 13:21:17 UTC  DONE  all conditions hold
2026-12-02 13:22:08 UTC  DONE  all conditions hold
```
