# How the run worked: P84_04_84_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_04_84_023

Page: cote 84, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 08:20:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:34 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=20
2026-12-02 08:05:30 UTC  CROP  P01 P01_c01.jpg scan_box=723,43,955,158 size=700x347
2026-12-02 08:05:30 UTC  CROP  P01 P01_c02.jpg scan_box=522,55,645,164 size=700x620
2026-12-02 08:05:30 UTC  CROP  P02 P02_c01.jpg scan_box=533,249,674,346 size=700x482
2026-12-02 08:05:30 UTC  CROP  P02 P02_c02.jpg scan_box=691,240,902,339 size=700x328
2026-12-02 08:05:30 UTC  CROP  P05 P05_c01.jpg scan_box=1425,447,1578,517 size=700x320
2026-12-02 08:05:31 UTC  CROP  P06 P06_c01.jpg scan_box=800,741,1102,810 size=700x160
2026-12-02 08:05:31 UTC  CROP  P07 P07_c01.jpg scan_box=676,839,834,928 size=700x394
2026-12-02 08:05:31 UTC  CROP  P08 P08_c01.jpg scan_box=750,937,884,1012 size=700x392
2026-12-02 08:05:31 UTC  CROP  P08 P08_c02.jpg scan_box=1070,914,1213,1013 size=700x485
2026-12-02 08:05:31 UTC  CROP  P10 P10_c01.jpg scan_box=1160,1009,1337,1091 size=700x324
2026-12-02 08:05:31 UTC  CROP  P12 P12_c01.jpg scan_box=476,1173,614,1243 size=700x355
2026-12-02 08:05:32 UTC  CROP  P13 P13_c01.jpg scan_box=564,1245,654,1328 size=700x646
2026-12-02 08:05:32 UTC  CROP  P13 P13_c02.jpg scan_box=1298,1167,1517,1267 size=700x320
2026-12-02 08:05:32 UTC  CROP  P19 P19_c01.jpg scan_box=1110,2256,1300,2303 size=700x173
2026-12-02 08:05:32 UTC  CROP  P19 P19_c02.jpg scan_box=1116,2297,1281,2345 size=700x204
2026-12-02 08:05:32 UTC  CROP  P20 P20_c01.jpg scan_box=1418,2268,1576,2324 size=700x248
2026-12-02 08:05:32 UTC  CROP  P19 P19_c03.jpg scan_box=1318,2190,1525,2269 size=700x267
2026-12-02 08:06:48 UTC  READINGS  places=11 letters=20 seen_sha256=6e9bcd7667a951795ae3a074e1f19a63ba9378edb9bfeb96217d10435228fb45
2026-12-02 08:07:35 UTC  CROP  P17 P17_c01.jpg scan_box=1427,2004,1502,2072 size=700x635
2026-12-02 08:09:42 UTC  APPLY  places=11 changed=8 page_sha256=186b55a61a1a1acb9b994ab07fc4e59f855934cd1956265f4b1d55d4f103617c answers_sha256=374e9f5ae6ca21b3590ff9c358e8eb9e7b08b110abfcd312853b5b00023f3ec9 unknown_commands=0
2026-12-02 08:09:42 UTC  DONE  all conditions hold
2026-12-02 08:20:08 UTC  DONE  all conditions hold
```
