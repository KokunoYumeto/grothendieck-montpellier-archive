# How the run worked: Q90_04_90_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_04_90_008

Page: cote 90, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:16 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=32
2026-12-02 12:58:54 UTC  CROP  P01 P01_c01.jpg scan_box=430,114,512,199 size=675x700
2026-12-02 12:58:54 UTC  CROP  P02 P02_c01.jpg scan_box=504,140,717,200 size=700x197
2026-12-02 12:58:55 UTC  CROP  P04 P04_c01.jpg scan_box=717,315,946,407 size=700x281
2026-12-02 12:58:55 UTC  CROP  P05 P05_c01.jpg scan_box=1166,315,1380,407 size=700x301
2026-12-02 12:58:55 UTC  CROP  P07 P07_c01.jpg scan_box=1330,414,1417,500 size=700x692
2026-12-02 12:58:56 UTC  CROP  P08 P08_c01.jpg scan_box=273,520,350,592 size=700x655
2026-12-02 12:58:56 UTC  CROP  P11 P11_c01.jpg scan_box=274,627,400,715 size=700x489
2026-12-02 12:58:57 UTC  CROP  P14 P14_c01.jpg scan_box=694,750,808,850 size=700x614
2026-12-02 12:58:57 UTC  CROP  P15 P15_c01.jpg scan_box=482,851,747,936 size=700x225
2026-12-02 12:58:58 UTC  CROP  P17 P17_c01.jpg scan_box=283,1069,372,1153 size=700x661
2026-12-02 12:58:58 UTC  CROP  P18 P18_c01.jpg scan_box=344,1067,571,1150 size=700x256
2026-12-02 12:58:58 UTC  CROP  P19 P19_c01.jpg scan_box=851,1055,1071,1139 size=700x267
2026-12-02 12:58:59 UTC  CROP  P22 P22_c01.jpg scan_box=648,1263,985,1345 size=700x170
2026-12-02 12:58:59 UTC  CROP  P24 P24_c01.jpg scan_box=294,1453,393,1548 size=700x672
2026-12-02 12:58:59 UTC  CROP  P25 P25_c01.jpg scan_box=776,1530,1047,1625 size=700x245
2026-12-02 12:59:00 UTC  CROP  P29 P29_c01.jpg scan_box=1369,1836,1509,1900 size=700x320
2026-12-02 12:59:00 UTC  CROP  P30 P30_c01.jpg scan_box=1330,1900,1654,1987 size=700x188
2026-12-02 12:59:01 UTC  CROP  P31 P31_c01.jpg scan_box=1450,1989,1547,2063 size=700x534
2026-12-02 12:59:01 UTC  CROP  P32 P32_c01.jpg scan_box=1539,1985,1643,2065 size=700x538
2026-12-02 12:59:49 UTC  READINGS  places=21 letters=41 seen_sha256=6494383ce23cb4925d056c40527631fa6dcdcc05469044ff43358d7885c056b0
2026-12-02 13:02:32 UTC  APPLY  places=21 changed=7 page_sha256=69e580d4dbca571618dd197d4f8bc6245b54c411754efa3db349f366052b42d9 answers_sha256=9c3f03aec5955932b8ebe4ee96e7b722ffaf32d25c9f6c2407bba2531789f6c2 unknown_commands=0
2026-12-02 13:02:32 UTC  DONE  all conditions hold
2026-12-02 13:25:48 UTC  DONE  all conditions hold
```
