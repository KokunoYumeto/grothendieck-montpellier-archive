# How the run worked: Q85_05_85_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_05_85_027

Page: cote 85, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:56 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=25
2026-12-02 11:53:48 UTC  CROP  P01 P01_c01.jpg scan_box=984,121,1405,230 size=700x181
2026-12-02 11:53:48 UTC  CROP  P02 P02_c01.jpg scan_box=595,212,706,306 size=700x593
2026-12-02 11:53:48 UTC  CROP  P03 P03_c01.jpg scan_box=295,331,582,416 size=700x207
2026-12-02 11:53:48 UTC  CROP  P05 P05_c01.jpg scan_box=407,417,569,500 size=700x359
2026-12-02 11:53:49 UTC  CROP  P09 P09_c01.jpg scan_box=964,532,1184,619 size=700x277
2026-12-02 11:53:49 UTC  CROP  P10 P10_c01.jpg scan_box=1221,521,1570,691 size=700x341
2026-12-02 11:53:49 UTC  CROP  P11 P11_c01.jpg scan_box=512,603,739,686 size=700x256
2026-12-02 11:53:49 UTC  CROP  P13 P13_c01.jpg scan_box=1203,662,1388,734 size=700x272
2026-12-02 11:53:49 UTC  CROP  P15 P15_c01.jpg scan_box=1350,849,1522,943 size=700x383
2026-12-02 11:53:50 UTC  CROP  P15 P15_c02.jpg scan_box=309,933,534,1016 size=700x258
2026-12-02 11:53:50 UTC  CROP  P15 P15_c03.jpg scan_box=682,927,1050,1033 size=700x202
2026-12-02 11:53:50 UTC  CROP  P16 P16_c01.jpg scan_box=660,1044,1102,1140 size=700x152
2026-12-02 11:53:50 UTC  CROP  P19 P19_c01.jpg scan_box=1075,1164,1201,1278 size=700x633
2026-12-02 11:53:50 UTC  CROP  P20 P20_c01.jpg scan_box=954,1311,1346,1415 size=700x186
2026-12-02 11:53:51 UTC  CROP  P21 P21_c01.jpg scan_box=280,1415,494,1488 size=700x239
2026-12-02 11:53:51 UTC  CROP  P22 P22_c01.jpg scan_box=1288,1402,1564,1498 size=700x243
2026-12-02 11:53:51 UTC  CROP  P23 P23_c01.jpg scan_box=626,1495,1308,1565 size=700x72
2026-12-02 11:53:51 UTC  CROP  P24 P24_c01.jpg scan_box=555,1551,1156,1689 size=700x161
2026-12-02 11:53:51 UTC  CROP  P27 P27_c01.jpg scan_box=22,770,282,1120 size=520x700
2026-12-02 11:53:52 UTC  CROP  P27 P27_c02.jpg scan_box=12,1102,301,1447 size=586x700
2026-12-02 11:55:47 UTC  READINGS  places=18 letters=33 seen_sha256=9c2ba0180853ca6f6023b51fd43790b53ce6f4a693a7112eb53cd859c7d1c198
2026-12-02 11:57:24 UTC  CROP  X01 X01_c01.jpg scan_box=918,1162,1107,1238 size=700x281 on=G03
2026-12-02 11:58:48 UTC  CROP  P27 P27_c03.jpg scan_box=152,1010,368,1198 size=700x609 on=page.jpg
2026-12-02 11:59:24 UTC  CROP  P27 P27_c04.jpg scan_box=17,1180,168,1289 size=700x505
2026-12-02 12:01:24 UTC  APPLY  places=18 changed=10 page_sha256=34b610ad54afa6b01a222698497574856748a490fb02f378dd391d9af7be79af answers_sha256=6dcc7176d918040f0ca24da318dea400f6c882697824b6ef1c9051b3cf0faed8 unknown_commands=0
2026-12-02 12:01:24 UTC  DONE  all conditions hold
2026-12-02 12:35:11 UTC  DONE  all conditions hold
```
