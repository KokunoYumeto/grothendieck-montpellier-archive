# How the run worked: Q157x5_20_157-5_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_20_157-5_102

Page: cote 157-5, scan 102. Written by tools/done.py from out/progress.log, 2026-12-03 18:23:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:18:40 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=21
2026-12-03 18:19:30 UTC  CROP  P01 P01_c01.jpg scan_box=755,43,856,112 size=700x478
2026-12-03 18:19:30 UTC  CROP  P02 P02_c01.jpg scan_box=985,39,1664,181 size=700x146
2026-12-03 18:19:31 UTC  CROP  P04 P04_c01.jpg scan_box=1145,176,1300,269 size=700x420
2026-12-03 18:19:31 UTC  CROP  P07 P07_c01.jpg scan_box=751,443,1032,573 size=700x324
2026-12-03 18:19:31 UTC  CROP  P12 P12_c01.jpg scan_box=510,1152,706,1251 size=700x354
2026-12-03 18:19:31 UTC  CROP  P14 P14_c01.jpg scan_box=539,1561,781,1657 size=700x278
2026-12-03 18:19:31 UTC  CROP  P15 P15_c01.jpg scan_box=247,1718,374,1797 size=700x435
2026-12-03 18:19:31 UTC  CROP  P17 P17_c01.jpg scan_box=1358,1560,1629,1685 size=700x323
2026-12-03 18:19:31 UTC  CROP  P19 P19_c01.jpg scan_box=894,1975,1128,2070 size=700x284
2026-12-03 18:19:32 UTC  CROP  P20 P20_c01.jpg scan_box=1126,1951,1240,2043 size=700x565
2026-12-03 18:19:32 UTC  CROP  P21 P21_c01.jpg scan_box=280,2136,481,2233 size=700x338
2026-12-03 18:20:31 UTC  READINGS  places=11 letters=11 seen_sha256=e3ab18bab0e8379e04411aff367b3d0415fd7cf3b696e7003e8660c706f3f3cd
2026-12-03 18:21:38 UTC  CROP  X01 X01_c01.jpg scan_box=902,863,989,915 size=700x418 on=G03
2026-12-03 18:21:38 UTC  CROP  P15 P15_c02.jpg scan_box=1513,1463,1652,1562 size=700x499
2026-12-03 18:23:46 UTC  APPLY  places=11 changed=8 page_sha256=b91392ecf593ac536ae0eadbdb5162a50419d4ee453c4bec930828283c473d61 answers_sha256=9304d06cff7851549d6c8b12a061bc3b71fea3ea2b1929e8bcf25d6eadf1cf21 unknown_commands=0
2026-12-03 18:23:47 UTC  DONE  all conditions hold
```
