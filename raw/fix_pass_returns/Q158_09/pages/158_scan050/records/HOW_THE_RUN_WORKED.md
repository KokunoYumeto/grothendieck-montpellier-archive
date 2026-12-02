# How the run worked: Q158_09_158_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_09_158_050

Page: cote 158, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: P28 (none (G05 x0.93)).

## The log

```
2026-12-02 09:15:09 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=29
2026-12-02 09:17:13 UTC  CROP  P01 P01_c01.jpg scan_box=735,16,825,104 size=700x684
2026-12-02 09:17:13 UTC  CROP  P04 P04_c01.jpg scan_box=701,188,1024,275 size=700x189
2026-12-02 09:17:13 UTC  CROP  P04 P04_c02.jpg scan_box=1076,196,1413,282 size=700x179
2026-12-02 09:17:14 UTC  CROP  P05 P05_c01.jpg scan_box=658,260,998,322 size=700x128
2026-12-02 09:17:14 UTC  CROP  P06 P06_c01.jpg scan_box=662,548,1026,657 size=700x210
2026-12-02 09:17:14 UTC  CROP  P07 P07_c01.jpg scan_box=263,660,620,750 size=700x176
2026-12-02 09:17:14 UTC  CROP  P08 P08_c01.jpg scan_box=756,647,1072,741 size=700x208
2026-12-02 09:17:14 UTC  CROP  P09 P09_c01.jpg scan_box=1372,639,1623,724 size=700x237
2026-12-02 09:17:15 UTC  CROP  P11 P11_c01.jpg scan_box=1405,734,1664,811 size=700x208
2026-12-02 09:17:15 UTC  CROP  P12 P12_c01.jpg scan_box=1063,756,1666,895 size=700x161
2026-12-02 09:17:15 UTC  CROP  P13 P13_c01.jpg scan_box=261,932,545,1040 size=700x266
2026-12-02 09:17:15 UTC  CROP  P14 P14_c01.jpg scan_box=681,1031,832,1157 size=700x584 on=G03
2026-12-02 09:17:15 UTC  CROP  P15 P15_c01.jpg scan_box=685,1055,824,1176 size=700x609
2026-12-02 09:17:15 UTC  CROP  P17 P17_c01.jpg scan_box=1121,1251,1291,1326 size=700x309
2026-12-02 09:17:15 UTC  CROP  P18 P18_c01.jpg scan_box=806,1340,908,1410 size=700x480
2026-12-02 09:17:16 UTC  CROP  P20 P20_c01.jpg scan_box=1307,1345,1483,1422 size=700x306
2026-12-02 09:17:16 UTC  CROP  P21 P21_c01.jpg scan_box=977,1431,1063,1536 size=573x700
2026-12-02 09:17:16 UTC  CROP  P23 P23_c01.jpg scan_box=602,1615,980,1717 size=700x189
2026-12-02 09:17:16 UTC  CROP  P25 P25_c01.jpg scan_box=1295,1886,1410,1960 size=700x450
2026-12-02 09:17:16 UTC  CROP  P27 P27_c01.jpg scan_box=445,1981,761,2083 size=700x226
2026-12-02 09:17:16 UTC  CROP  P30 P30_c01.jpg scan_box=16,1161,268,1513 size=501x700 on=page.jpg
2026-12-02 09:18:19 UTC  READINGS  places=20 letters=39 seen_sha256=a2e4e02f072ba76a791a5c031c9fb8e9c8587e28b20fbec831257568aa3ccb88
2026-12-02 09:20:16 UTC  CROP  P11 P11_c02.jpg scan_box=1288,695,1680,809 size=700x204
2026-12-02 09:22:33 UTC  APPLY  places=20 changed=8 page_sha256=8d6e4f0a602ea272d9f6689ca491c9a79f209ffda7e302449f8c2361f4a0e3c4 answers_sha256=02bd349af6a9577272f868727f8e62b47b4c4057a2775bea00f9aa3d48d60d21 unknown_commands=0
2026-12-02 09:22:33 UTC  DONE  all conditions hold
2026-12-02 09:53:03 UTC  DONE  all conditions hold
```
