# How the run worked: Q157x2_34_157-2_171

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_34_157-2_171

Page: cote 157-2, scan 171. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:34 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-03 15:55:56 UTC  CROP  P02 P02_c01.jpg scan_box=424,306,501,400 size=573x700
2026-12-03 15:55:56 UTC  CROP  P02 P02_c02.jpg scan_box=1118,288,1310,384 size=700x350
2026-12-03 15:55:56 UTC  CROP  P03 P03_c01.jpg scan_box=1197,430,1383,524 size=700x354
2026-12-03 15:55:56 UTC  CROP  P04 P04_c01.jpg scan_box=658,570,751,645 size=700x565
2026-12-03 15:55:56 UTC  CROP  P06 P06_c01.jpg scan_box=860,944,1002,1045 size=700x498
2026-12-03 15:55:57 UTC  CROP  P06 P06_c02.jpg scan_box=1303,1031,1404,1100 size=700x478
2026-12-03 15:55:57 UTC  CROP  P07 P07_c01.jpg scan_box=1100,1120,1337,1197 size=700x227
2026-12-03 15:55:57 UTC  CROP  P08 P08_c01.jpg scan_box=1391,1112,1661,1187 size=700x194
2026-12-03 15:55:57 UTC  CROP  P09 P09_c01.jpg scan_box=264,1528,528,1627 size=700x262
2026-12-03 15:55:57 UTC  CROP  P10 P10_c01.jpg scan_box=269,1839,422,1899 size=700x275
2026-12-03 15:55:58 UTC  CROP  P11 P11_c01.jpg scan_box=839,1833,935,1932 size=679x700
2026-12-03 15:55:58 UTC  CROP  P11 P11_c02.jpg scan_box=1224,1805,1556,1960 size=700x327
2026-12-03 15:55:58 UTC  CROP  P12 P12_c01.jpg scan_box=431,1979,583,2048 size=700x318
2026-12-03 15:55:58 UTC  CROP  P14 P14_c01.jpg scan_box=287,2144,589,2235 size=700x211
2026-12-03 15:57:18 UTC  READINGS  places=11 letters=11 seen_sha256=2720f6c224063336de63066b48a301921055260b45023b2ffd26e518980ff04b
2026-12-03 15:58:26 UTC  CROP  P06 P06_c03.jpg scan_box=1012,1049,1139,1104 size=700x303
2026-12-03 15:58:26 UTC  CROP  X01 X01_c01.jpg scan_box=525,754,617,808 size=700x411 on=G02
2026-12-03 15:59:56 UTC  APPLY  places=11 changed=11 page_sha256=daa4f9f5c7eea43de623f39bb48fb331896d5ccc2d1a65792446e838c6590e9f answers_sha256=57f38013b2c8dd0c109d397cef1bafabe559cf04c068968640523a5b20eb88c3 unknown_commands=0
2026-12-03 15:59:56 UTC  DONE  all conditions hold
```
