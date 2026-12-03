# How the run worked: Q157x5_93_157-5_468

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_93_157-5_468

Page: cote 157-5, scan 468. Written by tools/done.py from out/progress.log, 2026-12-03 17:15:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:08:35 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=12
2026-12-03 17:09:43 UTC  CROP  P01 P01_c01.jpg scan_box=391,119,718,233 size=700x244
2026-12-03 17:09:43 UTC  CROP  P03 P03_c01.jpg scan_box=999,201,1266,323 size=700x320
2026-12-03 17:09:43 UTC  CROP  P04 P04_c01.jpg scan_box=651,509,755,641 size=552x700
2026-12-03 17:09:43 UTC  CROP  P05 P05_c01.jpg scan_box=1225,909,1372,1033 size=700x590
2026-12-03 17:09:44 UTC  CROP  P06 P06_c01.jpg scan_box=1445,924,1555,997 size=700x465
2026-12-03 17:09:44 UTC  CROP  P07 P07_c01.jpg scan_box=1161,1136,1342,1251 size=700x445
2026-12-03 17:09:44 UTC  CROP  P08 P08_c01.jpg scan_box=1350,1427,1604,1554 size=700x350
2026-12-03 17:09:44 UTC  CROP  P09 P09_c01.jpg scan_box=1463,1512,1629,1609 size=700x409
2026-12-03 17:09:45 UTC  CROP  P10 P10_c01.jpg scan_box=606,1797,872,1930 size=700x350
2026-12-03 17:09:45 UTC  CROP  P11 P11_c01.jpg scan_box=753,1885,934,2015 size=700x503
2026-12-03 17:09:45 UTC  CROP  P12 P12_c01.jpg scan_box=926,1877,1054,1969 size=700x503
2026-12-03 17:11:23 UTC  READINGS  places=11 letters=11 seen_sha256=62b71d543137efc5be4a9f6ee2a5bfddeaacc515474e05c29807fbe3e7028689
2026-12-03 17:13:31 UTC  CROP  P07 P07_c02.jpg scan_box=588,1883,814,2020 size=700x424 on=G03
2026-12-03 17:15:27 UTC  APPLY  places=11 changed=10 page_sha256=1086fbed9cf3eb837af6fe66127105d63e609081b38dc57a63264a7100e178ea answers_sha256=30c6c5192bcfcc162ac986d665ddb03ade52dfbbb3cd61fc6a39bf9c89c2dd02 unknown_commands=0
2026-12-03 17:15:27 UTC  DONE  all conditions hold
```
