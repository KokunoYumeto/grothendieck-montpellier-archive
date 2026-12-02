# How the run worked: Q107_01_107_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_01_107_016

Page: cote 107, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:29:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:19 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=22
2026-12-02 12:07:59 UTC  CROP  P02 P02_c01.jpg scan_box=690,124,834,259 size=700x656
2026-12-02 12:08:00 UTC  CROP  P02 P02_c02.jpg scan_box=872,136,1259,236 size=700x181
2026-12-02 12:08:00 UTC  CROP  P04 P04_c01.jpg scan_box=299,248,541,352 size=700x301
2026-12-02 12:08:00 UTC  CROP  P06 P06_c01.jpg scan_box=1012,324,1339,454 size=700x278
2026-12-02 12:08:00 UTC  CROP  P06 P06_c02.jpg scan_box=1367,331,1645,458 size=700x320
2026-12-02 12:08:00 UTC  CROP  P07 P07_c01.jpg scan_box=989,442,1314,592 size=700x323
2026-12-02 12:08:01 UTC  CROP  P12 P12_c01.jpg scan_box=1398,692,1485,787 size=641x700
2026-12-02 12:08:01 UTC  CROP  P13 P13_c01.jpg scan_box=265,810,702,945 size=700x216 on=page.jpg
2026-12-02 12:08:01 UTC  CROP  P14 P14_c01.jpg scan_box=1100,785,1570,922 size=700x204
2026-12-02 12:08:01 UTC  CROP  P15 P15_c01.jpg scan_box=927,924,1367,1030 size=700x169
2026-12-02 12:08:01 UTC  CROP  P16 P16_c01.jpg scan_box=1723,910,2190,1013 size=700x154
2026-12-02 12:08:02 UTC  CROP  P17 P17_c01.jpg scan_box=1483,995,1871,1105 size=700x198
2026-12-02 12:08:02 UTC  CROP  P20 P20_c01.jpg scan_box=322,1290,781,1404 size=700x174
2026-12-02 12:08:02 UTC  CROP  P22 P22_c01.jpg scan_box=1621,1388,2135,1534 size=700x199
2026-12-02 12:09:55 UTC  READINGS  places=15 letters=30 seen_sha256=93cc7cb621202707956bb3992018a4239fb5e970487b2e22207cb8b62961fd16
2026-12-02 12:12:06 UTC  CROP  X01 X01_c01.jpg scan_box=820,1292,1011,1395 size=700x377 on=G03
2026-12-02 12:12:06 UTC  CROP  X02 X02_c01.jpg scan_box=2016,1138,2219,1291 size=700x528 on=G03
2026-12-02 12:12:07 UTC  CROP  P16 P16_c02.jpg scan_box=1495,909,1864,997 size=700x167
2026-12-02 12:12:07 UTC  CROP  P06 P06_c03.jpg scan_box=1140,245,1288,332 size=700x411
2026-12-02 12:15:36 UTC  APPLY  places=15 changed=11 page_sha256=e0da6016e378234523a9d9e8a7aa2403acc57f5caa673a9f14d617f569d0be0b answers_sha256=aa239cd5c7c5c68bcbc128718c928f31a662b62c19a1a0915f2d594eaaa509af unknown_commands=0
2026-12-02 12:15:36 UTC  DONE  all conditions hold
2026-12-02 12:29:49 UTC  DONE  all conditions hold
```
