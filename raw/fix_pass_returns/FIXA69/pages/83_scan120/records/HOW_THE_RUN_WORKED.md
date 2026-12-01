# How the run worked: FIXA69_83_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA69_83_120

Page: cote 83, scan 120. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:57:39 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=0
2026-12-01 10:58:56 UTC  CROP  P01 P01_c01.jpg scan_box=863,164,1043,258 size=700x366
2026-12-01 10:58:58 UTC  CROP  P02 P02_c01.jpg scan_box=783,324,862,401 size=700x682
2026-12-01 10:59:00 UTC  CROP  P03 P03_c01.jpg scan_box=1428,277,1554,394 size=700x650
2026-12-01 10:59:03 UTC  CROP  P04 P04_c01.jpg scan_box=292,507,375,621 size=510x700
2026-12-01 10:59:04 UTC  CROP  P06 P06_c01.jpg scan_box=1385,492,1546,546 size=700x235
2026-12-01 10:59:06 UTC  CROP  P07 P07_c01.jpg scan_box=1016,616,1111,669 size=700x391
2026-12-01 10:59:08 UTC  CROP  P08 P08_c01.jpg scan_box=1293,543,1409,595 size=700x314
2026-12-01 10:59:14 UTC  CROP  P10 P10_c01.jpg scan_box=291,867,383,938 size=700x540
2026-12-01 10:59:17 UTC  CROP  P12 P12_c01.jpg scan_box=450,1094,537,1185 size=669x700
2026-12-01 10:59:21 UTC  CROP  P13 P13_c01.jpg scan_box=520,1182,798,1278 size=700x242 on=G03
2026-12-01 10:59:23 UTC  CROP  P14 P14_c01.jpg scan_box=1041,1262,1187,1345 size=700x398
2026-12-01 10:59:26 UTC  CROP  P18 P18_c01.jpg scan_box=1244,1458,1341,1533 size=700x541
2026-12-01 10:59:57 UTC  CROP  P05 P05_c01.jpg scan_box=788,505,1205,570 size=700x109
2026-12-01 11:00:00 UTC  CROP  P11 P11_c01.jpg scan_box=1038,815,1124,889 size=700x602 on=G01
2026-12-01 11:00:02 UTC  CROP  P15 P15_c01.jpg scan_box=1208,1269,1322,1343 size=700x454
2026-12-01 11:00:03 UTC  CROP  P20 P20_c01.jpg scan_box=848,1531,1399,1662 size=700x166
2026-12-01 11:00:09 UTC  CROP  P21 P21_c01.jpg scan_box=253,1775,667,1891 size=700x196
2026-12-01 11:00:51 UTC  READINGS  places=21 letters=29 seen_sha256=a2dcd8f583120407548b0b74b10fb27289f5e74d8e4e1ebe9f1330f904379931
2026-12-01 11:01:33 UTC  CROP  P08 P08_c02.jpg scan_box=1142,544,1554,691 size=700x250
2026-12-01 11:01:33 UTC  CROP  P09 P09_c01.jpg scan_box=793,733,1074,809 size=700x189
2026-12-01 11:01:33 UTC  CROP  P17 P17_c01.jpg scan_box=1130,1381,1541,1490 size=700x186
2026-12-01 11:01:34 UTC  CROP  P21 P21_c02.jpg scan_box=465,1773,674,1857 size=700x281
2026-12-01 11:04:47 UTC  APPLY  places=21 changed=6 page_sha256=03d1ac3904426fe74dceb114f32e9b4b420db66cd335290abfb4cc7611176a54 answers_sha256=d223626dbcc909189174be5d1b75b99000ef6b72b1aeb1302d299e37316d45c5 unknown_commands=0
2026-12-01 11:05:21 UTC  DONE  all conditions hold
2026-12-01 15:37:23 UTC  DONE  all conditions hold
```
