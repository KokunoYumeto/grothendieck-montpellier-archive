# How the run worked: Q157x3_05_157-3_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_05_157-3_023

Page: cote 157-3, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:32 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=21
2026-12-03 15:49:29 UTC  CROP  P01 P01_c01.jpg scan_box=616,77,693,196 size=453x700
2026-12-03 15:49:30 UTC  CROP  P01 P01_c02.jpg scan_box=1317,80,1516,167 size=700x306
2026-12-03 15:49:30 UTC  CROP  P06 P06_c01.jpg scan_box=630,777,756,871 size=700x522
2026-12-03 15:49:31 UTC  CROP  P06 P06_c02.jpg scan_box=897,761,1302,872 size=700x192
2026-12-03 15:49:31 UTC  CROP  P10 P10_c01.jpg scan_box=613,1174,998,1285 size=700x202
2026-12-03 15:49:31 UTC  CROP  P10 P10_c02.jpg scan_box=972,1144,1136,1261 size=700x499
2026-12-03 15:49:32 UTC  CROP  P14 P14_c01.jpg scan_box=935,1357,1135,1460 size=700x360
2026-12-03 15:49:32 UTC  CROP  P15 P15_c01.jpg scan_box=1344,1307,1561,1432 size=700x403
2026-12-03 15:49:32 UTC  CROP  P19 P19_c01.jpg scan_box=697,1882,1082,1979 size=700x176
2026-12-03 15:49:33 UTC  CROP  P20 P20_c01.jpg scan_box=867,2006,1047,2123 size=700x455
2026-12-03 15:49:33 UTC  CROP  P21 P21_c01.jpg scan_box=820,2257,1186,2329 size=700x138
2026-12-03 15:49:33 UTC  CROP  P22 P22_c01.jpg scan_box=1346,695,1664,860 size=700x363 on=G02
2026-12-03 15:49:34 UTC  CROP  X01 X01_c01.jpg scan_box=1261,1645,1439,1745 size=700x393 on=G04
2026-12-03 15:50:49 UTC  READINGS  places=9 letters=9 seen_sha256=14d01fe07c36162a896c2fdedb7506bdf16e9764dec2cd8623b43eebe48103d2
2026-12-03 15:52:48 UTC  APPLY  places=9 changed=8 page_sha256=a1030766d55a4b200a86b650e1c9f96a5a3eb0fd80b4acbc0fe13e9fa14440b6 answers_sha256=d9670189378d0b1591b597400fcc1bacaef39f024d7633dd9f42f773bddf27a6 unknown_commands=0
2026-12-03 15:52:48 UTC  DONE  all conditions hold
```
