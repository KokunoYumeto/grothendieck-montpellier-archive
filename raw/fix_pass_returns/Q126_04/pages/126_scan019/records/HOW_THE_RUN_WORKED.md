# How the run worked: Q126_04_126_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_04_126_019

Page: cote 126, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:18:01 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=10
2026-12-02 12:19:32 UTC  CROP  P01 P01_c01.jpg scan_box=504,205,1153,343 size=700x149 on=page.jpg
2026-12-02 12:19:32 UTC  CROP  P02 P02_c01.jpg scan_box=1185,546,1284,624 size=700x552
2026-12-02 12:19:32 UTC  CROP  P03 P03_c01.jpg scan_box=507,688,650,787 size=700x485
2026-12-02 12:19:32 UTC  CROP  P04 P04_c01.jpg scan_box=1409,872,1665,989 size=700x320
2026-12-02 12:19:33 UTC  CROP  P05 P05_c01.jpg scan_box=697,990,842,1078 size=700x425
2026-12-02 12:19:33 UTC  CROP  P06 P06_c01.jpg scan_box=894,1089,1018,1184 size=700x536
2026-12-02 12:19:33 UTC  CROP  P06 P06_c02.jpg scan_box=1129,1089,1263,1192 size=700x538
2026-12-02 12:19:33 UTC  CROP  P07 P07_c01.jpg scan_box=844,1215,936,1320 size=613x700
2026-12-02 12:19:33 UTC  CROP  P07 P07_c02.jpg scan_box=979,1560,1354,1629 size=700x129
2026-12-02 12:19:34 UTC  CROP  P08 P08_c01.jpg scan_box=1466,1645,1581,1769 size=649x700
2026-12-02 12:19:34 UTC  CROP  P09 P09_c01.jpg scan_box=494,1988,971,2063 size=700x110
2026-12-02 12:19:34 UTC  CROP  P10 P10_c01.jpg scan_box=19,1986,160,2131 size=681x700 on=page.jpg
2026-12-02 12:19:34 UTC  CROP  P11 P11_c01.jpg scan_box=99,1757,535,1960 size=700x326 on=page.jpg
2026-12-02 12:19:34 UTC  CROP  P12 P12_c01.jpg scan_box=19,2009,130,2127 size=658x700 on=page.jpg
2026-12-02 12:20:52 UTC  READINGS  places=12 letters=24 seen_sha256=abb52f52b6cc25cc032eee7e3cf96721843aa982fcb9ac4e876c96b599529795
2026-12-02 12:22:35 UTC  CROP  P01 P01_c02.jpg scan_box=756,64,1123,191 size=700x242 on=page.jpg
2026-12-02 12:25:28 UTC  APPLY  places=12 changed=8 page_sha256=5134dc1440e39e0ff60c71f303641b858278dc5b00e28da5f3263baca82d518f answers_sha256=600186c52cecdd8b9f6b32d8c96944f0f9614e74adb4fc2a155298855262f5b5 unknown_commands=0
2026-12-02 12:25:28 UTC  DONE  all conditions hold
2026-12-02 12:55:41 UTC  APPLY  places=12 changed=8 page_sha256=049acb1e640e71d2a102cc19cc848c4cb41f41fd521fa2a39129da363d56b499 answers_sha256=43f003814f366d016268e15bc14c4f224579e2dde90a3faa3c279a4d5db09017 unknown_commands=0
2026-12-02 12:55:41 UTC  DONE  all conditions hold
2026-12-02 13:02:02 UTC  DONE  all conditions hold
```
