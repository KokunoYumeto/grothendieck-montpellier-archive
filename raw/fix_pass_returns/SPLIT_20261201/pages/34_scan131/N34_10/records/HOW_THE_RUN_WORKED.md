# How the run worked: N34_10_34_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_10_34_131

Page: cote 34, scan 131. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:56:08 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=8
2026-12-01 17:56:37 UTC  CROP  P02 P02_c01.jpg scan_box=511,170,675,276 size=700x452
2026-12-01 17:56:37 UTC  CROP  P13 P13_c01.jpg scan_box=324,669,400,747 size=682x700
2026-12-01 17:56:38 UTC  CROP  P14 P14_c01.jpg scan_box=1093,615,1169,688 size=700x672
2026-12-01 17:56:38 UTC  CROP  P15 P15_c01.jpg scan_box=839,702,957,805 size=700x611
2026-12-01 17:56:39 UTC  CROP  P16 P16_c01.jpg scan_box=1074,684,1148,785 size=513x700
2026-12-01 17:56:39 UTC  CROP  P20 P20_c01.jpg scan_box=673,970,785,1054 size=700x525
2026-12-01 17:56:39 UTC  CROP  P21 P21_c01.jpg scan_box=32,89,218,295 size=632x700 on=page.jpg
2026-12-01 17:56:39 UTC  CROP  P22 P22_c01.jpg scan_box=32,423,241,627 size=700x683 on=page.jpg
2026-12-01 17:56:39 UTC  CROP  P23 P23_c01.jpg scan_box=35,1071,426,1268 size=700x353 on=page.jpg
2026-12-01 17:57:22 UTC  READINGS  places=9 letters=18 seen_sha256=df4656cfd7ae12d98a488652ed196e06d21296f817a1e407c3e2ac5265a72584
2026-12-01 17:57:52 UTC  CROP  P02 P02_c02.jpg scan_box=579,223,618,268 size=607x700
2026-12-01 17:57:53 UTC  CROP  P21 P21_c02.jpg scan_box=140,149,203,230 size=544x700 on=page.jpg
2026-12-01 17:58:40 UTC  APPLY  places=9 changed=4 page_sha256=b9c4ae214cae6273bd876be52a6d2d112a6fe6b4d7459168c774685038bdd34a answers_sha256=6df06b3ac5e6128c90a2af1ca79b16bbcd6af24f0a53e07200b6814d7eae0568 unknown_commands=0
2026-12-01 17:58:41 UTC  DONE  all conditions hold
2026-12-01 18:06:01 UTC  DONE  all conditions hold
```
