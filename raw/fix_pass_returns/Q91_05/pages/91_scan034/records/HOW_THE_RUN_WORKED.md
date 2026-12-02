# How the run worked: Q91_05_91_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_05_91_034

Page: cote 91, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:33:39 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=21
2026-12-02 11:34:42 UTC  CROP  P01 P01_c01.jpg scan_box=550,40,1241,152 size=700x113
2026-12-02 11:34:42 UTC  CROP  P02 P02_c01.jpg scan_box=565,243,893,319 size=700x162
2026-12-02 11:34:42 UTC  CROP  P03 P03_c01.jpg scan_box=987,258,1112,346 size=700x493
2026-12-02 11:34:42 UTC  CROP  P04 P04_c01.jpg scan_box=305,306,993,392 size=700x88
2026-12-02 11:34:43 UTC  CROP  P05 P05_c01.jpg scan_box=1130,303,1567,402 size=700x159
2026-12-02 11:34:43 UTC  CROP  P06 P06_c01.jpg scan_box=519,374,686,424 size=700x210
2026-12-02 11:34:43 UTC  CROP  P07 P07_c01.jpg scan_box=539,456,711,519 size=700x256
2026-12-02 11:34:43 UTC  CROP  P08 P08_c01.jpg scan_box=1131,647,1541,729 size=700x140
2026-12-02 11:34:44 UTC  CROP  P09 P09_c01.jpg scan_box=210,794,278,886 size=517x700
2026-12-02 11:34:44 UTC  CROP  P10 P10_c01.jpg scan_box=340,791,432,862 size=700x540
2026-12-02 11:34:44 UTC  CROP  P11 P11_c01.jpg scan_box=641,811,769,900 size=700x487
2026-12-02 11:34:44 UTC  CROP  P12 P12_c01.jpg scan_box=820,809,942,874 size=700x373
2026-12-02 11:34:44 UTC  CROP  P13 P13_c01.jpg scan_box=1003,805,1164,884 size=700x343
2026-12-02 11:34:44 UTC  CROP  P14 P14_c01.jpg scan_box=218,922,277,1005 size=498x700
2026-12-02 11:34:45 UTC  CROP  P15 P15_c01.jpg scan_box=212,1086,310,1169 size=700x593
2026-12-02 11:34:45 UTC  CROP  P17 P17_c01.jpg scan_box=652,1180,780,1250 size=700x383
2026-12-02 11:34:45 UTC  CROP  P18 P18_c01.jpg scan_box=1020,1166,1258,1247 size=700x238
2026-12-02 11:34:45 UTC  CROP  P19 P19_c01.jpg scan_box=198,1305,340,1420 size=700x567 on=page.jpg
2026-12-02 11:34:45 UTC  CROP  P20 P20_c01.jpg scan_box=679,1422,783,1493 size=700x478
2026-12-02 11:34:45 UTC  CROP  P25 P25_c01.jpg scan_box=25,794,215,903 size=700x402 on=G02
2026-12-02 11:36:09 UTC  READINGS  places=20 letters=38 seen_sha256=a80fe9fa2b9e1f0daa0e19117b1b07c49d2cd1c72c3c0abcc1338b997c664b3d
2026-12-02 11:37:49 UTC  CROP  P07 P07_c02.jpg scan_box=624,485,910,564 size=700x193
2026-12-02 11:37:50 UTC  CROP  P07 P07_c03.jpg scan_box=323,416,641,496 size=700x176
2026-12-02 11:39:45 UTC  APPLY  places=20 changed=12 page_sha256=6168b12e153742e1778b8fe0e0bf1d6d0d581ed1161bc35de1ae0dcc0b0bea36 answers_sha256=66eb570f90b923a63ec9ed9bb21e64f301c23181871181e86ae81d5300a4ca3b unknown_commands=0
2026-12-02 11:39:45 UTC  DONE  all conditions hold
2026-12-02 12:18:07 UTC  DONE  all conditions hold
```
