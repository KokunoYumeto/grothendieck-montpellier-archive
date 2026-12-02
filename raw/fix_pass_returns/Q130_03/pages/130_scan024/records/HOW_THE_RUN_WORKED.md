# How the run worked: Q130_03_130_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_03_130_024

Page: cote 130, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:06 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-02 12:42:59 UTC  CROP  P01 P01_c01.jpg scan_box=777,39,945,162 size=700x512
2026-12-02 12:42:59 UTC  CROP  P02 P02_c01.jpg scan_box=976,187,1088,266 size=700x494
2026-12-02 12:42:59 UTC  CROP  P03 P03_c01.jpg scan_box=388,317,557,420 size=700x427
2026-12-02 12:42:59 UTC  CROP  P04 P04_c01.jpg scan_box=1150,307,1274,384 size=700x435
2026-12-02 12:43:00 UTC  CROP  P05 P05_c01.jpg scan_box=805,506,1024,697 size=700x611
2026-12-02 12:43:00 UTC  CROP  P06 P06_c01.jpg scan_box=1313,528,1633,762 size=700x512 on=G02
2026-12-02 12:43:00 UTC  CROP  P07 P07_c01.jpg scan_box=537,751,909,874 size=700x231 on=G02
2026-12-02 12:43:00 UTC  CROP  P08 P08_c01.jpg scan_box=312,883,537,1070 size=700x582
2026-12-02 12:44:09 UTC  CROP  P09 P09_c01.jpg scan_box=653,1009,928,1184 size=700x445 on=G03
2026-12-02 12:44:09 UTC  CROP  P10 P10_c01.jpg scan_box=1034,1012,1395,1132 size=700x233 on=G03
2026-12-02 12:44:09 UTC  CROP  P10 P10_c02.jpg scan_box=1015,1121,1171,1246 size=700x561 on=G03
2026-12-02 12:44:09 UTC  CROP  P11 P11_c01.jpg scan_box=1492,864,1772,1132 size=700x670
2026-12-02 12:44:09 UTC  CROP  P11 P11_c02.jpg scan_box=1565,1081,1807,1314 size=700x674
2026-12-02 12:44:09 UTC  CROP  P11 P11_c03.jpg scan_box=1837,808,2097,1297 size=372x700 on=page.jpg
2026-12-02 12:44:10 UTC  CROP  P12 P12_c01.jpg scan_box=483,1199,731,1334 size=700x381
2026-12-02 12:44:10 UTC  CROP  P12 P12_c02.jpg scan_box=474,1354,755,1554 size=700x498
2026-12-02 12:45:28 UTC  READINGS  places=12 letters=24 seen_sha256=060e17b880f5edfaf6b1dff3ac3f3f42a3d5399aebea0c04f79ce4421f7f0b94
2026-12-02 12:48:28 UTC  CROP  P03 P03_c02.jpg scan_box=428,322,528,414 size=700x644
2026-12-02 12:48:28 UTC  CROP  P05 P05_c02.jpg scan_box=401,485,510,750 size=288x700
2026-12-02 12:48:29 UTC  CROP  P12 P12_c03.jpg scan_box=491,1268,570,1319 size=700x452
2026-12-02 12:50:50 UTC  APPLY  places=12 changed=8 page_sha256=41f3fd5efdff341e97958ade16e6e8049dae60ccb79993e381abf287bc54b626 answers_sha256=51db5a3605d7ac34244def880a621cd517fd806c0db6ba708590547bf6a4ef6a unknown_commands=0
2026-12-02 12:50:50 UTC  DONE  all conditions hold
2026-12-02 12:52:11 UTC  DONE  all conditions hold
```
