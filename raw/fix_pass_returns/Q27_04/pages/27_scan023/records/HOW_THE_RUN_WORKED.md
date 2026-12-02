# How the run worked: Q27_04_27_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_04_27_023

Page: cote 27, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:47 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=7
2026-12-02 11:55:32 UTC  CROP  P01 P01_c01.jpg scan_box=1320,1560,1620,2095 size=393x700 on=page.jpg
2026-12-02 11:55:33 UTC  CROP  P01 P01_c02.jpg scan_box=1206,1079,1623,1602 size=558x700 on=page.jpg
2026-12-02 11:55:33 UTC  CROP  P01 P01_c03.jpg scan_box=750,1744,941,1866 size=700x447 on=G02
2026-12-02 11:55:33 UTC  CROP  P01 P01_c04.jpg scan_box=5,1762,231,1871 size=700x338 on=G02
2026-12-02 11:55:33 UTC  CROP  P01 P01_c05.jpg scan_box=890,1137,1206,1308 size=700x379 on=G01
2026-12-02 11:55:33 UTC  CROP  P02 P02_c01.jpg scan_box=1268,902,1454,1014 size=700x422 on=G01
2026-12-02 11:55:33 UTC  CROP  P03 P03_c01.jpg scan_box=755,826,1396,914 size=700x96 on=G01
2026-12-02 11:55:34 UTC  CROP  P04 P04_c01.jpg scan_box=199,807,737,886 size=700x103 on=G01
2026-12-02 11:55:34 UTC  CROP  P05 P05_c01.jpg scan_box=673,756,1311,830 size=700x81 on=G01
2026-12-02 11:55:34 UTC  CROP  P06 P06_c01.jpg scan_box=278,619,706,751 size=700x216 on=G01
2026-12-02 11:55:34 UTC  CROP  P07 P07_c01.jpg scan_box=868,545,1396,653 size=700x143 on=G01
2026-12-02 11:55:34 UTC  CROP  P08 P08_c01.jpg scan_box=14,2045,305,2125 size=700x192 on=G02
2026-12-02 11:56:53 UTC  READINGS  places=8 letters=16 seen_sha256=73cb48157e80171e293315cf2bf1528c783d371dce92b23ce4198905553c8b10
2026-12-02 11:58:08 UTC  CROP  P01 P01_c06.jpg scan_box=873,1480,1224,1777 size=700x592 on=G01
2026-12-02 11:59:31 UTC  APPLY  places=8 changed=4 page_sha256=5a5f4c7d6cb2b53ceabe4fec166247500c7f1946394717f947c565e7ec31fe71 answers_sha256=39c6bfcb00b64f9eeb4d4ca1b3e7a5ec27aafb9ae36979864c6c66421e615599 unknown_commands=4
2026-12-02 11:59:31 UTC  DONE  all conditions hold
2026-12-02 12:01:09 UTC  APPLY  places=8 changed=4 page_sha256=9d3ef0d1be07ac09b21ab92f565f813821db35b293243e505df137e144ecc9eb answers_sha256=e771585d41a1b5fdc68e9a1be178d79aa67f0de8d4821c949eb8089b7a9d1b07 unknown_commands=0
2026-12-02 12:01:09 UTC  DONE  all conditions hold
2026-12-02 12:17:12 UTC  APPLY  places=8 changed=4 page_sha256=9d3ef0d1be07ac09b21ab92f565f813821db35b293243e505df137e144ecc9eb answers_sha256=12d5c79cd830d13af1ce010e8ffc24e4e1e02a65a4d595d05258099bbb9d05d8 unknown_commands=0
2026-12-02 12:17:12 UTC  DONE  all conditions hold
2026-12-02 12:22:47 UTC  DONE  all conditions hold
```
