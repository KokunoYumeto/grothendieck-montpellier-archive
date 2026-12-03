# How the run worked: Q157x5a_03_157-5_541

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_03_157-5_541

Page: cote 157-5, scan 541. Written by tools/done.py from out/progress.log, 2026-12-03 17:35:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:29:32 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=13
2026-12-03 17:30:36 UTC  CROP  P01 P01_c01.jpg scan_box=690,94,761,173 size=629x700
2026-12-03 17:30:38 UTC  CROP  P02 P02_c01.jpg scan_box=674,344,871,453 size=700x387
2026-12-03 17:30:39 UTC  CROP  P02 P02_c02.jpg scan_box=876,355,994,446 size=700x540
2026-12-03 17:30:40 UTC  CROP  P04 P04_c01.jpg scan_box=742,673,1086,810 size=700x279
2026-12-03 17:30:41 UTC  CROP  P04 P04_c02.jpg scan_box=1084,665,1227,795 size=700x636
2026-12-03 17:30:42 UTC  CROP  P04 P04_c03.jpg scan_box=968,817,1322,971 size=700x305
2026-12-03 17:30:43 UTC  CROP  P05 P05_c01.jpg scan_box=713,993,952,1092 size=700x290
2026-12-03 17:30:44 UTC  CROP  P07 P07_c01.jpg scan_box=435,1459,594,1565 size=700x467
2026-12-03 17:30:45 UTC  CROP  P08 P08_c01.jpg scan_box=569,1696,751,1802 size=700x408
2026-12-03 17:30:46 UTC  CROP  P09 P09_c01.jpg scan_box=1183,1648,1550,1749 size=700x193
2026-12-03 17:30:47 UTC  CROP  P10 P10_c01.jpg scan_box=1507,1674,1606,1759 size=700x601
2026-12-03 17:30:48 UTC  CROP  P11 P11_c01.jpg scan_box=287,2008,500,2170 size=700x532
2026-12-03 17:30:49 UTC  CROP  P13 P13_c01.jpg scan_box=1042,1968,1179,2067 size=700x506
2026-12-03 17:30:50 UTC  CROP  P13 P13_c02.jpg scan_box=1170,1952,1532,2051 size=700x191
2026-12-03 17:32:22 UTC  READINGS  places=10 letters=10 seen_sha256=1b005d5d151387f72da942b4cd0f7b06ca6c8dd9aeb06bf1f4926bdc4f350373
2026-12-03 17:34:00 UTC  CROP  X01 X01_c01.jpg scan_box=600,1634,802,1730 size=700x333 on=G03
2026-12-03 17:35:02 UTC  APPLY  places=10 changed=10 page_sha256=75998ac805772fa47af4423f34890fa9a3fd11c7d4cdcfa64e4c1fd0a7c2af53 answers_sha256=41edfe581387411278af24b0085822e6aca0156d3b93d0959e782fb68083561a unknown_commands=0
2026-12-03 17:35:03 UTC  DONE  all conditions hold
```
