# How the run worked: Q156x1_02_156-1_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_02_156-1_009

Page: cote 156-1, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 19:32:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:29:31 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=12
2026-12-03 19:30:18 UTC  CROP  P01 P01_c01.jpg scan_box=1256,60,1498,150 size=700x260
2026-12-03 19:30:19 UTC  CROP  P03 P03_c01.jpg scan_box=273,411,408,513 size=700x529 on=G02
2026-12-03 19:30:19 UTC  CROP  P04 P04_c01.jpg scan_box=277,754,400,872 size=700x672
2026-12-03 19:30:19 UTC  CROP  P11 P11_c01.jpg scan_box=517,1481,799,1578 size=700x241
2026-12-03 19:30:19 UTC  CROP  P11 P11_c02.jpg scan_box=850,1440,1272,1539 size=700x164
2026-12-03 19:30:19 UTC  CROP  P12 P12_c01.jpg scan_box=282,1997,704,2168 size=700x284
2026-12-03 19:30:19 UTC  CROP  P13 P13_c01.jpg scan_box=19,23,354,542 size=452x700 on=page.jpg
2026-12-03 19:30:19 UTC  CROP  P14 P14_c01.jpg scan_box=31,559,256,903 size=458x700
2026-12-03 19:30:20 UTC  CROP  P15 P15_c01.jpg scan_box=44,811,324,1101 size=676x700 on=G02
2026-12-03 19:30:20 UTC  CROP  P15 P15_c02.jpg scan_box=0,1028,396,1754 size=382x700 on=G03
2026-12-03 19:31:05 UTC  READINGS  places=8 letters=16 seen_sha256=f1e3f7fbd60110f680308e7585da2590d9595321969f16364bb198e7756599e3
2026-12-03 19:31:37 UTC  CROP  P15 P15_c03.jpg scan_box=337,684,627,936 size=700x608 on=G02
2026-12-03 19:32:35 UTC  APPLY  places=8 changed=5 page_sha256=86430b9027bfaaea5c715c9d36f1a3ee6c41df1083aa988e9b22724484655d54 answers_sha256=8100e685af7e74d8e35f6884151eef91d7c188474dcd6b3d45b8b10a26c21b8a unknown_commands=0
2026-12-03 19:32:35 UTC  DONE  all conditions hold
```
