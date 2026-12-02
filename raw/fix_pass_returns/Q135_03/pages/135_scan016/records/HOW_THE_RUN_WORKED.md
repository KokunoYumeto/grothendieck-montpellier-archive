# How the run worked: Q135_03_135_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_03_135_016

Page: cote 135, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:04 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=27
2026-12-02 11:36:58 UTC  CROP  P01 P01_c01.jpg scan_box=1337,98,1651,193 size=700x212
2026-12-02 11:36:58 UTC  CROP  P03 P03_c01.jpg scan_box=841,277,1021,340 size=700x245
2026-12-02 11:36:58 UTC  CROP  P05 P05_c01.jpg scan_box=613,364,686,447 size=616x700
2026-12-02 11:36:58 UTC  CROP  P07 P07_c01.jpg scan_box=827,469,910,540 size=700x599
2026-12-02 11:36:58 UTC  CROP  P09 P09_c01.jpg scan_box=328,752,380,836 size=433x700
2026-12-02 11:36:59 UTC  CROP  P10 P10_c01.jpg scan_box=871,943,987,1035 size=700x555
2026-12-02 11:36:59 UTC  CROP  P12 P12_c01.jpg scan_box=681,1172,855,1270 size=700x394
2026-12-02 11:36:59 UTC  CROP  P14 P14_c01.jpg scan_box=670,1388,814,1479 size=700x442
2026-12-02 11:36:59 UTC  CROP  P15 P15_c01.jpg scan_box=834,1373,1596,1477 size=700x96
2026-12-02 11:36:59 UTC  CROP  P16 P16_c01.jpg scan_box=666,1453,806,1535 size=700x410
2026-12-02 11:37:00 UTC  CROP  P17 P17_c01.jpg scan_box=610,1645,694,1712 size=700x558
2026-12-02 11:37:00 UTC  CROP  P18 P18_c01.jpg scan_box=1035,1708,1421,1788 size=700x145
2026-12-02 11:37:00 UTC  CROP  P19 P19_c01.jpg scan_box=1381,1776,1493,1840 size=700x400
2026-12-02 11:37:00 UTC  CROP  P21 P21_c01.jpg scan_box=1125,1958,1192,2033 size=625x700
2026-12-02 11:37:00 UTC  CROP  P22 P22_c01.jpg scan_box=1217,1968,1310,2038 size=700x527
2026-12-02 11:37:00 UTC  CROP  P24 P24_c01.jpg scan_box=1431,2151,1574,2205 size=700x264
2026-12-02 11:37:00 UTC  CROP  P25 P25_c01.jpg scan_box=758,2192,904,2275 size=700x398
2026-12-02 11:37:01 UTC  CROP  P27 P27_c01.jpg scan_box=1413,2286,1560,2343 size=700x271
2026-12-02 11:37:01 UTC  CROP  P28 P28_c01.jpg scan_box=26,1286,348,1451 size=700x359
2026-12-02 11:38:44 UTC  READINGS  places=19 letters=36 seen_sha256=426757f94ad3d6771b4866149dbc2d9290468b1196ab329c04feb18093c1d581
2026-12-02 11:40:46 UTC  CROP  P01 P01_c02.jpg scan_box=295,147,924,257 size=700x122
2026-12-02 11:40:46 UTC  CROP  P19 P19_c02.jpg scan_box=585,1889,752,1962 size=700x306
2026-12-02 11:40:46 UTC  CROP  P28 P28_c02.jpg scan_box=35,1082,347,1312 size=700x516 on=G03
2026-12-02 11:43:10 UTC  APPLY  places=19 changed=9 page_sha256=9d961669618a9d58d2883cd80f87403e0498eb2656c9b2179d1f2c184a543153 answers_sha256=1e6c4b70c52b39450527b8db3d709730014e5fcbd30a08e29ce576a88be7d300 unknown_commands=0
2026-12-02 11:43:11 UTC  DONE  all conditions hold
2026-12-02 12:19:43 UTC  DONE  all conditions hold
```
