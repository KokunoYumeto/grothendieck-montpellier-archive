# How the run worked: Q12s_11_12_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_11_12_153

Page: cote 12, scan 153. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:44 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=20
2026-12-02 15:42:55 UTC  CROP  P01 P01_c01.jpg scan_box=494,139,1067,240 size=700x123
2026-12-02 15:42:56 UTC  CROP  P03 P03_c01.jpg scan_box=973,291,1524,380 size=700x113
2026-12-02 15:42:56 UTC  CROP  P06 P06_c01.jpg scan_box=282,718,361,792 size=700x656
2026-12-02 15:42:56 UTC  CROP  P07 P07_c01.jpg scan_box=1173,619,1315,731 size=700x552
2026-12-02 15:42:56 UTC  CROP  P10 P10_c01.jpg scan_box=1086,1067,1191,1133 size=700x440
2026-12-02 15:42:56 UTC  CROP  P14 P14_c01.jpg scan_box=393,1874,477,1972 size=600x700
2026-12-02 15:42:56 UTC  CROP  P15 P15_c01.jpg scan_box=1413,1853,1518,1896 size=700x287
2026-12-02 15:42:57 UTC  CROP  P16 P16_c01.jpg scan_box=852,1960,1020,2026 size=700x275
2026-12-02 15:42:57 UTC  CROP  P17 P17_c01.jpg scan_box=1045,1956,1160,2020 size=700x390
2026-12-02 15:42:57 UTC  CROP  P19 P19_c01.jpg scan_box=809,2062,923,2127 size=700x399
2026-12-02 15:42:57 UTC  CROP  P20 P20_c01.jpg scan_box=1335,2006,1571,2095 size=700x264
2026-12-02 15:43:45 UTC  CROP  X01 X01_c01.jpg scan_box=991,1215,1121,1276 size=700x328 on=G03
2026-12-02 15:43:46 UTC  CROP  X02 X02_c01.jpg scan_box=940,2020,1295,2111 size=700x179 on=G04
2026-12-02 15:45:04 UTC  READINGS  places=11 letters=13 seen_sha256=5350f9fe9b01e66e65dd80ed654b20edb4a49fdaf265518e5619125cfe2e8d1b
2026-12-02 15:48:11 UTC  APPLY  places=11 changed=3 page_sha256=5323c06ac3b0884d97564e8f39ac71f13b06398a6cbba70a897ddb4fb8c1fabd answers_sha256=2c86ceedb792bb045df7fe2ec694f98016c8a8e651436ffa8a76e4eb515d16b1 unknown_commands=0
2026-12-02 15:48:11 UTC  DONE  all conditions hold
```
