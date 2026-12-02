# How the run worked: Q90_04_90_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_04_90_010

Page: cote 90, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:57 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=24
2026-12-02 13:10:15 UTC  CROP  P04 P04_c01.jpg scan_box=896,165,1199,255 size=700x208
2026-12-02 13:10:15 UTC  CROP  P07 P07_c01.jpg scan_box=1331,253,1596,353 size=700x264
2026-12-02 13:10:15 UTC  CROP  P09 P09_c01.jpg scan_box=1426,355,1597,454 size=700x405
2026-12-02 13:10:15 UTC  CROP  P13 P13_c01.jpg scan_box=1307,1358,1668,1471 size=700x219
2026-12-02 13:10:16 UTC  CROP  P14 P14_c01.jpg scan_box=718,1452,984,1561 size=700x287
2026-12-02 13:10:16 UTC  CROP  P15 P15_c01.jpg scan_box=487,1559,1055,1663 size=700x128
2026-12-02 13:10:16 UTC  CROP  P17 P17_c01.jpg scan_box=295,1668,537,1770 size=700x295
2026-12-02 13:10:16 UTC  CROP  P18 P18_c01.jpg scan_box=819,1660,929,1750 size=700x573
2026-12-02 13:10:16 UTC  CROP  P19 P19_c01.jpg scan_box=1314,1652,1534,1745 size=700x296
2026-12-02 13:10:16 UTC  CROP  P20 P20_c01.jpg scan_box=499,1737,1167,1845 size=700x113
2026-12-02 13:10:17 UTC  CROP  P22 P22_c01.jpg scan_box=693,1953,974,2039 size=700x214
2026-12-02 13:10:17 UTC  CROP  P22 P22_c02.jpg scan_box=982,1925,1578,2028 size=700x121
2026-12-02 13:10:17 UTC  CROP  P23 P23_c01.jpg scan_box=358,2051,452,2120 size=700x514
2026-12-02 13:10:17 UTC  CROP  P24 P24_c01.jpg scan_box=1358,2002,1490,2092 size=700x477
2026-12-02 13:11:45 UTC  READINGS  places=15 letters=30 seen_sha256=715657acfd0c23bdd2be83a4fd8049fdbedf962cd6d46796ce07738aeae37f71
2026-12-02 13:13:16 UTC  CROP  X01 X01_c01.jpg scan_box=710,1956,946,2028 size=700x214 on=G04
2026-12-02 13:13:16 UTC  CROP  P11 P11_c01.jpg scan_box=260,686,609,792 size=700x213 on=G02
2026-12-02 13:13:39 UTC  CROP  X02 X02_c01.jpg scan_box=311,688,593,792 size=700x258 on=G02
2026-12-02 13:15:02 UTC  APPLY  places=15 changed=7 page_sha256=1bd005393e1294f28f8a3d3159dbc07f8d13598e1e917bc05651257b6d9e4ace answers_sha256=5f7e2a2f429486d81c7ad144ab403ec22fbd819ef67a941df17b5dd506114ee9 unknown_commands=0
2026-12-02 13:15:03 UTC  DONE  all conditions hold
2026-12-02 13:25:48 UTC  DONE  all conditions hold
```
