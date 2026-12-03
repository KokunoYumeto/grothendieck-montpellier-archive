# How the run worked: Q157x1_24_157-1_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_24_157-1_120

Page: cote 157-1, scan 120. Written by tools/done.py from out/progress.log, 2026-12-03 21:05:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:51:19 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-03 20:52:12 UTC  CROP  P01 P01_c01.jpg scan_box=940,93,999,174 size=510x700
2026-12-03 20:52:13 UTC  CROP  P03 P03_c01.jpg scan_box=254,208,398,282 size=700x360
2026-12-03 20:52:13 UTC  CROP  P04 P04_c01.jpg scan_box=968,183,1221,257 size=700x205
2026-12-03 20:52:13 UTC  CROP  P05 P05_c01.jpg scan_box=519,299,675,362 size=700x283
2026-12-03 20:52:13 UTC  CROP  P06 P06_c01.jpg scan_box=619,370,748,468 size=700x532
2026-12-03 20:52:13 UTC  CROP  P07 P07_c01.jpg scan_box=1180,555,1269,615 size=700x472
2026-12-03 20:52:13 UTC  CROP  P08 P08_c01.jpg scan_box=425,879,546,963 size=700x486
2026-12-03 20:52:14 UTC  CROP  P09 P09_c01.jpg scan_box=782,1011,1103,1093 size=700x179
2026-12-03 20:52:14 UTC  CROP  P10 P10_c01.jpg scan_box=405,1152,670,1232 size=700x211
2026-12-03 20:52:14 UTC  CROP  P11 P11_c01.jpg scan_box=413,1795,544,1870 size=700x401
2026-12-03 20:53:34 UTC  READINGS  places=8 letters=8 seen_sha256=4412e32a3b2e8049483af99c26f27ab6689ede988906a4d0d8553bc64e494275
2026-12-03 20:54:04 UTC  CROP  X01 X01_c01.jpg scan_box=1423,281,1500,338 size=700x518 on=G01
2026-12-03 20:54:04 UTC  CROP  X02 X02_c01.jpg scan_box=1518,549,1594,600 size=700x470 on=G02
2026-12-03 20:54:37 UTC  APPLY  places=8 changed=8 page_sha256=ebb97364cae3a481d98caf5826e1ab4e8a28c8de76347aba7cbd6e634c57b930 answers_sha256=42fde895d8f5756f22849c3231762a8bf6a35572ccaba692d6df8a014b88a55d unknown_commands=0
2026-12-03 20:54:37 UTC  DONE  all conditions hold
2026-12-03 21:05:07 UTC  DONE  all conditions hold
```
