# How the run worked: Q56_02_56_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_02_56_027

Page: cote 56, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:12 UTC.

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
| a letter | 10 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:40 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=13
2026-12-02 12:59:57 UTC  CROP  P01 P01_c01.jpg scan_box=372,88,761,199 size=700x200 on=G01
2026-12-02 12:59:57 UTC  CROP  P02 P02_c01.jpg scan_box=717,295,991,356 size=700x156 on=G02
2026-12-02 12:59:57 UTC  CROP  P03 P03_c01.jpg scan_box=989,305,1057,369 size=700x659 on=G02
2026-12-02 12:59:57 UTC  CROP  P04 P04_c01.jpg scan_box=1575,305,1641,369 size=700x679 on=G02
2026-12-02 12:59:58 UTC  CROP  P05 P05_c01.jpg scan_box=442,815,758,882 size=700x148 on=G03
2026-12-02 12:59:58 UTC  CROP  P06 P06_c01.jpg scan_box=264,1239,320,1300 size=643x700 on=G04
2026-12-02 12:59:58 UTC  CROP  P07 P07_c01.jpg scan_box=851,1243,915,1304 size=700x667 on=G04
2026-12-02 12:59:58 UTC  CROP  P08 P08_c01.jpg scan_box=1580,1702,1674,1761 size=700x439 on=G05
2026-12-02 12:59:59 UTC  CROP  P09 P09_c01.jpg scan_box=516,1807,743,1893 size=700x265 on=G06
2026-12-02 12:59:59 UTC  CROP  P10 P10_c01.jpg scan_box=260,1911,317,1962 size=700x626 on=G06
2026-12-02 12:59:59 UTC  CROP  P14 P14_c01.jpg scan_box=1593,22,1670,84 size=700x564 on=page.jpg
2026-12-02 12:59:59 UTC  CROP  P15 P15_c01.jpg scan_box=179,1392,313,1480 size=700x460 on=page.jpg
2026-12-02 13:00:58 UTC  CROP  P14 P14_c02.jpg scan_box=256,1133,851,1189 size=700x66 on=G04
2026-12-02 13:00:58 UTC  CROP  P15 P15_c02.jpg scan_box=1536,1082,1685,1170 size=700x413 on=page.jpg
2026-12-02 13:01:34 UTC  READINGS  places=15 letters=28 seen_sha256=2400ed3e8713d52c8e59dfcf43e5b714ee73ecee0e6f41154261f5871534f102
2026-12-02 13:03:02 UTC  CROP  P14 P14_c03.jpg scan_box=1150,68,1502,153 size=700x169 on=page.jpg
2026-12-02 13:03:02 UTC  CROP  X01 X01_c01.jpg scan_box=248,1468,554,1538 size=700x160 on=page.jpg
2026-12-02 13:03:03 UTC  CROP  X02 X02_c01.jpg scan_box=256,1132,852,1225 size=700x109 on=G04
2026-12-02 13:05:52 UTC  APPLY  places=15 changed=5 page_sha256=c7211354c24b3e0172807da6099a899754ae00a06ce7ef05a6bf6aadf07a797f answers_sha256=699ebb83a9ea4c81fb557f7fcd487b250f9af427ac94cf20395722c6517b773c unknown_commands=0
2026-12-02 13:05:52 UTC  DONE  all conditions hold
2026-12-02 13:07:12 UTC  DONE  all conditions hold
```
