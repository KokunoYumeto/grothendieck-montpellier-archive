# How the run worked: Q157x4_36_157-4_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_36_157-4_181

Page: cote 157-4, scan 181. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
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
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:16 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=24
2026-12-03 15:34:58 UTC  CROP  P07 P07_c01.jpg scan_box=943,444,1047,537 size=700x626
2026-12-03 15:34:59 UTC  CROP  P08 P08_c01.jpg scan_box=433,700,524,773 size=700x562 on=G01
2026-12-03 15:34:59 UTC  CROP  P09 P09_c01.jpg scan_box=871,657,1015,749 size=700x447 on=G01
2026-12-03 15:34:59 UTC  CROP  P10 P10_c01.jpg scan_box=694,774,794,853 size=700x553
2026-12-03 15:35:00 UTC  CROP  P11 P11_c01.jpg scan_box=1020,798,1461,912 size=700x181
2026-12-03 15:35:00 UTC  CROP  P14 P14_c01.jpg scan_box=305,1418,531,1513 size=700x294
2026-12-03 15:35:01 UTC  CROP  P16 P16_c01.jpg scan_box=758,1630,1028,1733 size=700x267 on=G03
2026-12-03 15:35:01 UTC  CROP  P24 P24_c01.jpg scan_box=567,2161,688,2276 size=700x665
2026-12-03 15:35:59 UTC  READINGS  places=8 letters=8 seen_sha256=bbdac0a4f16893fa7f942f0163cb546f3e13b41eddcac7a83cf0b6b57a3e4aa6
2026-12-03 15:37:21 UTC  CROP  X01 X01_c01.jpg scan_box=1262,245,1515,341 size=700x266 on=G01
2026-12-03 15:37:21 UTC  CROP  X02 X02_c01.jpg scan_box=295,1834,494,1907 size=700x257 on=G03
2026-12-03 15:38:26 UTC  APPLY  places=8 changed=8 page_sha256=b4195b280d9683d0501d1c79187ed47f7238385e0c4e16c100c9cd8f14323b1e answers_sha256=f204cdffce171367396f314bee19e8dc0686157fc6cfc06d7c16993d8a3a61e3 unknown_commands=0
2026-12-03 15:38:26 UTC  DONE  all conditions hold
2026-12-03 15:57:23 UTC  DONE  all conditions hold
```
