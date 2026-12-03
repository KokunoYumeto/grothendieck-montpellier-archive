# How the run worked: Q157x4_08_157-4_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_08_157-4_040

Page: cote 157-4, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 17:30:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 2 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:20:07 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=15
2026-12-03 17:21:13 UTC  CROP  P01 P01_c01.jpg scan_box=166,81,381,164 size=700x270 on=G02
2026-12-03 17:21:13 UTC  CROP  P04 P04_c01.jpg scan_box=949,226,1096,378 size=677x700
2026-12-03 17:21:13 UTC  CROP  P06 P06_c01.jpg scan_box=1001,375,1310,454 size=700x179
2026-12-03 17:21:13 UTC  CROP  P07 P07_c01.jpg scan_box=1174,462,1611,551 size=700x143
2026-12-03 17:21:13 UTC  CROP  P08 P08_c01.jpg scan_box=1323,550,1466,630 size=700x392
2026-12-03 17:21:13 UTC  CROP  P09 P09_c01.jpg scan_box=247,688,578,819 size=700x277 on=G03
2026-12-03 17:21:14 UTC  CROP  P10 P10_c01.jpg scan_box=632,627,1450,766 size=700x119 on=G03
2026-12-03 17:21:14 UTC  CROP  P11 P11_c01.jpg scan_box=228,808,461,923 size=700x345
2026-12-03 17:21:14 UTC  CROP  P13 P13_c01.jpg scan_box=810,1198,910,1331 size=526x700
2026-12-03 17:21:14 UTC  CROP  P14 P14_c01.jpg scan_box=299,1769,435,1859 size=700x463
2026-12-03 17:21:14 UTC  CROP  P14 P14_c02.jpg scan_box=454,1748,623,1856 size=700x447
2026-12-03 17:21:14 UTC  CROP  P15 P15_c01.jpg scan_box=809,1853,1031,1928 size=700x236
2026-12-03 17:21:15 UTC  CROP  P16 P16_c01.jpg scan_box=5,478,341,1085 size=387x700 on=G02
2026-12-03 17:21:37 UTC  CROP  P10 P10_c02.jpg scan_box=1146,602,1632,752 size=700x216 on=G02
2026-12-03 17:23:10 UTC  READINGS  places=12 letters=12 seen_sha256=552c038b3aa6194be99bf09f3f224e19dd1b0320cf366d753fddb0004f095ba4
2026-12-03 17:25:23 UTC  CROP-REFUSED  P01 used=14 cap=14
2026-12-03 17:25:23 UTC  CROP-REFUSED  P04 used=14 cap=14
2026-12-03 17:26:16 UTC  APPLY  places=12 changed=11 page_sha256=6af43ea173f26c52f6272462bbcb49ca355ee8e6dd8aaf693d2656ee74ca8c9a answers_sha256=af6b5a77170a6c1ddf8dda2bf8289daa32d904bd0a262f38b2cf0bec1090f8c9 unknown_commands=0
2026-12-03 17:26:16 UTC  DONE  all conditions hold
2026-12-03 17:30:39 UTC  DONE  all conditions hold
```
