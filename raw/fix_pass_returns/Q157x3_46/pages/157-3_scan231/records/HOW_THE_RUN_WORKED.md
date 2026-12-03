# How the run worked: Q157x3_46_157-3_231

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_46_157-3_231

Page: cote 157-3, scan 231. Written by tools/done.py from out/progress.log, 2026-12-03 19:11:44 UTC.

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
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:03:45 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=17
2026-12-03 19:04:47 UTC  CROP  P02 P02_c01.jpg scan_box=516,314,802,428 size=700x279
2026-12-03 19:04:47 UTC  CROP  P02 P02_c02.jpg scan_box=1257,284,1569,406 size=700x274
2026-12-03 19:04:47 UTC  CROP  P05 P05_c01.jpg scan_box=666,815,987,936 size=700x264
2026-12-03 19:04:47 UTC  CROP  P05 P05_c02.jpg scan_box=1074,763,1431,1005 size=700x475
2026-12-03 19:04:48 UTC  CROP  P05 P05_c03.jpg scan_box=1386,799,1650,902 size=700x273
2026-12-03 19:04:48 UTC  CROP  P06 P06_c01.jpg scan_box=384,1061,482,1156 size=700x679
2026-12-03 19:04:48 UTC  CROP  P09 P09_c01.jpg scan_box=181,1358,669,1490 size=700x189
2026-12-03 19:04:48 UTC  CROP  P11 P11_c01.jpg scan_box=540,1504,1124,1658 size=700x185
2026-12-03 19:04:48 UTC  CROP  P13 P13_c01.jpg scan_box=262,1755,531,1865 size=700x286
2026-12-03 19:04:48 UTC  CROP  P14 P14_c01.jpg scan_box=249,1830,624,1950 size=700x224
2026-12-03 19:04:48 UTC  CROP  P15 P15_c01.jpg scan_box=595,1861,894,2019 size=700x370
2026-12-03 19:04:48 UTC  CROP  P15 P15_c02.jpg scan_box=1087,1813,1462,1955 size=700x265
2026-12-03 19:06:26 UTC  READINGS  places=8 letters=8 seen_sha256=460b87ea5b7a0ce32928a961ef7d9e72ff620c093b0ba208ac9dbec2ad2166ee
2026-12-03 19:08:57 UTC  CROP  X01 X01_c01.jpg scan_box=860,1109,1015,1218 size=700x492 on=G02
2026-12-03 19:11:10 UTC  APPLY  places=8 changed=6 page_sha256=2efeffb8263d11c056f63e1f557d8ad950d816d6af17def3d16c8019bad204b0 answers_sha256=92ab474605f48e4f4f5380d5dd60b0a5b759c2c842846465e20fadcfe3ca1f86 unknown_commands=0
2026-12-03 19:11:10 UTC  DONE  all conditions hold
2026-12-03 19:11:44 UTC  DONE  all conditions hold
```
