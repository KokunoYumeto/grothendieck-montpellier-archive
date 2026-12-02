# How the run worked: Q31_07_31_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_07_31_091

Page: cote 31, scan 91. Written by tools/done.py from out/progress.log, 2026-12-02 13:40:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:10:12 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=11
2026-12-02 13:12:36 UTC  CROP  P01 P01_c01.jpg scan_box=1355,50,1670,240 size=700x422 on=page.jpg
2026-12-02 13:12:36 UTC  CROP  P02 P02_c01.jpg scan_box=733,264,873,340 size=700x380
2026-12-02 13:12:37 UTC  CROP  P03 P03_c01.jpg scan_box=1354,255,1456,323 size=700x467
2026-12-02 13:12:37 UTC  CROP  P04 P04_c01.jpg scan_box=1296,347,1378,427 size=700x683
2026-12-02 13:12:37 UTC  CROP  P05 P05_c01.jpg scan_box=1370,532,1569,667 size=700x475 on=G02
2026-12-02 13:12:38 UTC  CROP  P05 P05_c02.jpg scan_box=1416,663,1609,784 size=700x439 on=G02
2026-12-02 13:12:38 UTC  CROP  P06 P06_c01.jpg scan_box=377,737,527,827 size=700x420
2026-12-02 13:12:39 UTC  CROP  P08 P08_c01.jpg scan_box=814,876,1207,1011 size=700x240
2026-12-02 13:12:39 UTC  CROP  P09 P09_c01.jpg scan_box=1241,858,1497,1002 size=700x394
2026-12-02 13:12:39 UTC  CROP  P11 P11_c01.jpg scan_box=695,1432,1094,1546 size=700x200
2026-12-02 13:14:39 UTC  READINGS  places=9 letters=18 seen_sha256=c936a960c282ac67bd79e98f0267a1b171ccb38bea9b3091966890ccfc960db3
2026-12-02 13:15:39 UTC  CROP  P01 P01_c02.jpg scan_box=515,263,728,331 size=700x223 on=G01
2026-12-02 13:15:39 UTC  CROP  P04 P04_c02.jpg scan_box=934,1322,1026,1411 size=700x677 on=G03
2026-12-02 13:19:21 UTC  APPLY  places=9 changed=6 page_sha256=525ba213af0a5f298a998fccde24be5cc8c058ddb7e05d96e29860622df27915 answers_sha256=3eb5e4b52d265068f6656ae2db6460288b721051a41e03afad62a4c71ad9e373 unknown_commands=1
2026-12-02 13:19:21 UTC  DONE  all conditions hold
2026-12-02 13:40:54 UTC  DONE  all conditions hold
```
