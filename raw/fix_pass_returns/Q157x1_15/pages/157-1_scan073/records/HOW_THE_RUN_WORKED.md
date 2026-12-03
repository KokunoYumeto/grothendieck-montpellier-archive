# How the run worked: Q157x1_15_157-1_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_15_157-1_073

Page: cote 157-1, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 16:23:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:16:16 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=21
2026-12-03 16:18:16 UTC  CROP  P01 P01_c01.jpg scan_box=414,105,479,174 size=659x700
2026-12-03 16:18:16 UTC  CROP  P02 P02_c01.jpg scan_box=682,307,1029,403 size=700x194
2026-12-03 16:18:16 UTC  CROP  P04 P04_c01.jpg scan_box=469,785,624,885 size=700x452
2026-12-03 16:18:17 UTC  CROP  P05 P05_c01.jpg scan_box=191,875,419,976 size=700x310 on=G03
2026-12-03 16:18:17 UTC  CROP  P07 P07_c01.jpg scan_box=1379,860,1593,981 size=700x396
2026-12-03 16:18:17 UTC  CROP  P09 P09_c01.jpg scan_box=1152,1078,1231,1162 size=658x700
2026-12-03 16:18:17 UTC  CROP  P17 P17_c01.jpg scan_box=1054,1837,1309,1919 size=700x225
2026-12-03 16:18:17 UTC  CROP  P22 P22_c01.jpg scan_box=35,376,306,671 size=643x700 on=G02
2026-12-03 16:18:18 UTC  CROP  P22 P22_c02.jpg scan_box=16,870,349,1193 size=700x679 on=G03
2026-12-03 16:18:18 UTC  CROP  P23 P23_c01.jpg scan_box=573,619,1164,906 size=700x340 on=G02
2026-12-03 16:18:18 UTC  CROP  P24 P24_c01.jpg scan_box=1268,377,1659,835 size=598x700
2026-12-03 16:18:18 UTC  CROP  P24 P24_c02.jpg scan_box=1381,687,1659,1036 size=558x700
2026-12-03 16:19:50 UTC  READINGS  places=10 letters=10 seen_sha256=f0661fd18f392bafd71af6da3396da991fa4055d34ff3656c240c21ef1c6d480
2026-12-03 16:21:22 UTC  CROP-REFUSED  P22 used=12 cap=12
2026-12-03 16:23:56 UTC  APPLY  places=10 changed=8 page_sha256=770a03dfd10f7e5fa880a70989f4b4e8ba4d7851edde8e549196f2ba1ef8e1ee answers_sha256=f8e962e04e3ab9a00d84962e36f7718eb897eed6889e1f7c5cbdc3d96b76a22f unknown_commands=0
2026-12-03 16:23:56 UTC  DONE  all conditions hold
```
