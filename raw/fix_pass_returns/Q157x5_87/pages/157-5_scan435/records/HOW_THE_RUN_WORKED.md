# How the run worked: Q157x5_87_157-5_435

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_87_157-5_435

Page: cote 157-5, scan 435. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:26 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=32
2026-12-03 15:18:35 UTC  CROP  P03 P03_c01.jpg scan_box=1093,186,1178,275 size=669x700
2026-12-03 15:18:35 UTC  CROP  P04 P04_c01.jpg scan_box=416,291,511,365 size=700x545
2026-12-03 15:18:36 UTC  CROP  P09 P09_c01.jpg scan_box=1244,709,1574,813 size=700x221
2026-12-03 15:18:36 UTC  CROP  P10 P10_c01.jpg scan_box=397,886,502,972 size=700x573
2026-12-03 15:18:36 UTC  CROP  P11 P11_c01.jpg scan_box=262,985,326,1085 size=448x700
2026-12-03 15:18:36 UTC  CROP  P15 P15_c01.jpg scan_box=860,1225,1021,1320 size=700x413
2026-12-03 15:18:36 UTC  CROP  P17 P17_c01.jpg scan_box=1277,1403,1371,1490 size=700x648
2026-12-03 15:18:37 UTC  CROP  P19 P19_c01.jpg scan_box=1392,1585,1538,1672 size=700x417
2026-12-03 15:18:37 UTC  CROP  P23 P23_c01.jpg scan_box=798,1797,947,1894 size=700x456
2026-12-03 15:18:37 UTC  CROP  P25 P25_c01.jpg scan_box=1404,1721,1670,1844 size=700x324
2026-12-03 15:18:37 UTC  CROP  P26 P26_c01.jpg scan_box=650,1962,1104,2059 size=700x150
2026-12-03 15:18:38 UTC  CROP  P31 P31_c01.jpg scan_box=722,2212,916,2293 size=700x292 on=G05
2026-12-03 15:18:38 UTC  CROP  P31 P31_c02.jpg scan_box=946,2192,1210,2269 size=700x204 on=G05
2026-12-03 15:20:46 UTC  READINGS  places=12 letters=12 seen_sha256=de6c6b970bfd75b70fde4dcb8d0572b6eeb4864a1b5e6c72e7e9172e44b178ef
2026-12-03 15:22:55 UTC  CROP  P26 P26_c02.jpg scan_box=1264,1918,1478,2001 size=700x271
2026-12-03 15:26:27 UTC  APPLY  places=12 changed=9 page_sha256=f654934c6632b565fd0cb770cf1f7380ea67ef6b6371ae075612697362abad36 answers_sha256=93618e554fa32898a0f91070438539fc97ea9b66510447e2195004635a46a241 unknown_commands=0
2026-12-03 15:26:27 UTC  DONE  all conditions hold
```
