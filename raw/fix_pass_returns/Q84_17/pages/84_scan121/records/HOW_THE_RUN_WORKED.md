# How the run worked: Q84_17_84_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_17_84_121

Page: cote 84, scan 121. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:01 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=23
2026-12-02 11:36:19 UTC  CROP  P01 P01_c01.jpg scan_box=476,83,537,148 size=657x700
2026-12-02 11:36:20 UTC  CROP  P02 P02_c01.jpg scan_box=1280,80,1354,154 size=700x700
2026-12-02 11:36:20 UTC  CROP  P03 P03_c01.jpg scan_box=1047,147,1152,258 size=662x700
2026-12-02 11:36:20 UTC  CROP  P04 P04_c01.jpg scan_box=1287,225,1389,345 size=595x700
2026-12-02 11:36:20 UTC  CROP  P05 P05_c01.jpg scan_box=1084,301,1171,400 size=615x700
2026-12-02 11:36:20 UTC  CROP  P05 P05_c02.jpg scan_box=1367,300,1660,413 size=700x270
2026-12-02 11:36:20 UTC  CROP  P06 P06_c01.jpg scan_box=1208,395,1443,520 size=700x372
2026-12-02 11:36:21 UTC  CROP  P07 P07_c01.jpg scan_box=1452,403,1625,489 size=700x348
2026-12-02 11:36:21 UTC  CROP  P08 P08_c01.jpg scan_box=279,534,522,677 size=700x412
2026-12-02 11:36:21 UTC  CROP  P09 P09_c01.jpg scan_box=813,508,1025,617 size=700x360
2026-12-02 11:36:21 UTC  CROP  P10 P10_c01.jpg scan_box=1144,500,1280,582 size=700x422
2026-12-02 11:36:21 UTC  CROP  P11 P11_c01.jpg scan_box=1109,678,1371,755 size=700x206
2026-12-02 11:36:21 UTC  CROP  P12 P12_c01.jpg scan_box=254,795,676,892 size=700x161
2026-12-02 11:36:22 UTC  CROP  P13 P13_c01.jpg scan_box=241,912,481,1001 size=700x260
2026-12-02 11:36:22 UTC  CROP  P14 P14_c01.jpg scan_box=781,857,913,946 size=700x472
2026-12-02 11:36:22 UTC  CROP  P17 P17_c01.jpg scan_box=703,1369,1024,1467 size=700x214
2026-12-02 11:36:22 UTC  CROP  P18 P18_c01.jpg scan_box=1156,1476,1283,1579 size=700x568
2026-12-02 11:36:22 UTC  CROP  P19 P19_c01.jpg scan_box=1493,1417,1641,1518 size=700x478
2026-12-02 11:36:22 UTC  CROP  P20 P20_c01.jpg scan_box=217,1807,393,1871 size=700x255
2026-12-02 11:36:23 UTC  CROP  P22 P22_c01.jpg scan_box=565,1796,1087,2060 size=700x354
2026-12-02 11:36:23 UTC  CROP  P23 P23_c01.jpg scan_box=988,2099,1236,2180 size=700x229
2026-12-02 11:36:23 UTC  CROP  P24 P24_c01.jpg scan_box=1142,1342,1476,1454 size=700x235 on=G03
2026-12-02 11:36:23 UTC  CROP  P24 P24_c02.jpg scan_box=1422,1292,1660,1424 size=700x388 on=G03
2026-12-02 11:38:35 UTC  READINGS  places=21 letters=40 seen_sha256=44c731fa9ea619acff4d5658da5fdd1ad60888bd1e54ea1e6b081716b689916b
2026-12-02 11:38:50 UTC  CROP  X01 X01_c01.jpg scan_box=517,894,689,977 size=700x338 on=G02
2026-12-02 11:41:30 UTC  APPLY  places=21 changed=14 page_sha256=3862498ca198b47514d91d142efe69d7246fa7faedc1bcaa648ed94804045186 answers_sha256=542380a957553b2d18753d01d147309cb5fe46457c54371fd23842454129daa4 unknown_commands=0
2026-12-02 11:41:30 UTC  DONE  all conditions hold
2026-12-02 11:59:20 UTC  APPLY  places=21 changed=14 page_sha256=3862498ca198b47514d91d142efe69d7246fa7faedc1bcaa648ed94804045186 answers_sha256=542380a957553b2d18753d01d147309cb5fe46457c54371fd23842454129daa4 unknown_commands=0
2026-12-02 11:59:20 UTC  DONE  all conditions hold
2026-12-02 12:00:09 UTC  DONE  all conditions hold
```
