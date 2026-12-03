# How the run worked: Q157x5_22_157-5_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_22_157-5_112

Page: cote 157-5, scan 112. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:13:08 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=14
2026-12-03 16:14:08 UTC  CROP  P02 P02_c01.jpg scan_box=659,300,881,389 size=700x281
2026-12-03 16:14:08 UTC  CROP  P02 P02_c02.jpg scan_box=955,297,1230,374 size=700x196
2026-12-03 16:14:08 UTC  CROP  P03 P03_c01.jpg scan_box=1061,382,1385,490 size=700x233
2026-12-03 16:14:09 UTC  CROP  P04 P04_c01.jpg scan_box=274,510,811,610 size=700x130
2026-12-03 16:14:09 UTC  CROP  P06 P06_c01.jpg scan_box=1250,729,1512,816 size=700x232
2026-12-03 16:14:09 UTC  CROP  P08 P08_c01.jpg scan_box=1392,838,1504,914 size=700x475
2026-12-03 16:14:09 UTC  CROP  P09 P09_c01.jpg scan_box=629,1062,830,1138 size=700x265
2026-12-03 16:14:09 UTC  CROP  P09 P09_c02.jpg scan_box=852,1194,978,1301 size=700x594
2026-12-03 16:14:10 UTC  CROP  P11 P11_c01.jpg scan_box=608,1797,695,1848 size=700x410
2026-12-03 16:14:10 UTC  CROP  P13 P13_c01.jpg scan_box=756,1962,910,2056 size=700x427
2026-12-03 16:15:01 UTC  READINGS  places=8 letters=8 seen_sha256=6d8a255e111e3fde02ecef69f815c85289ee6bdba64c2b0c16dd890feab55d96
2026-12-03 16:16:10 UTC  CROP  X01 X01_c01.jpg scan_box=1506,122,1610,185 size=700x424 on=G01
2026-12-03 16:16:10 UTC  CROP  X02 X02_c01.jpg scan_box=279,233,378,305 size=700x509 on=G01
2026-12-03 16:16:10 UTC  CROP  X03 X03_c01.jpg scan_box=297,915,419,980 size=700x373 on=G02
2026-12-03 16:17:31 UTC  APPLY  places=8 changed=10 page_sha256=e4640c38404c6c11f4d23db96f40785911afca6223a615fc662dc68961a992f7 answers_sha256=668df563de5c903bd92b296e1889d75114d6a0236b4b1f6bc77be86c4eb15c0c unknown_commands=0
2026-12-03 16:17:32 UTC  DONE  all conditions hold
2026-12-03 16:29:51 UTC  DONE  all conditions hold
```
