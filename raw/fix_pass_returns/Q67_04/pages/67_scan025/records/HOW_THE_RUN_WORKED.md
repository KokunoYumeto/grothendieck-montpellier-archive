# How the run worked: Q67_04_67_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_04_67_025

Page: cote 67, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 19:28:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:24:55 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=13
2026-12-02 19:25:37 UTC  CROP  P01 P01_c01.jpg scan_box=299,118,674,234 size=700x217
2026-12-02 19:25:37 UTC  CROP  P02 P02_c01.jpg scan_box=944,129,1139,216 size=700x312
2026-12-02 19:25:37 UTC  CROP  P03 P03_c01.jpg scan_box=428,204,701,268 size=700x164
2026-12-02 19:25:38 UTC  CROP  P04 P04_c01.jpg scan_box=175,243,710,392 size=700x195
2026-12-02 19:25:38 UTC  CROP  P05 P05_c01.jpg scan_box=913,410,1332,505 size=700x159
2026-12-02 19:25:39 UTC  CROP  P06 P06_c01.jpg scan_box=424,623,655,682 size=700x179 on=G02
2026-12-02 19:25:39 UTC  CROP  P11 P11_c01.jpg scan_box=1188,951,1428,1053 size=700x298 on=page.jpg
2026-12-02 19:25:40 UTC  CROP  P07 P07_c01.jpg scan_box=809,668,1086,770 size=700x258 on=page.jpg
2026-12-02 19:25:41 UTC  CROP  P08 P08_c01.jpg scan_box=619,770,800,887 size=700x452 on=page.jpg
2026-12-02 19:26:28 UTC  READINGS  places=7 letters=14 seen_sha256=14e5b82b29fd9eef3c88eb209d24fba67125b10078e3746873bef73018f0887b
2026-12-02 19:27:30 UTC  CROP  P09 P09_c01.jpg scan_box=119,956,213,1079 size=535x700 on=page.jpg
2026-12-02 19:27:30 UTC  CROP  P10 P10_c01.jpg scan_box=648,951,867,1077 size=700x403 on=page.jpg
2026-12-02 19:27:31 UTC  CROP  P12 P12_c01.jpg scan_box=382,1091,666,1202 size=700x274 on=page.jpg
2026-12-02 19:27:31 UTC  CROP  P13 P13_c01.jpg scan_box=899,1143,1101,1246 size=700x357 on=page.jpg
2026-12-02 19:27:31 UTC  CROP  X01 X01_c01.jpg scan_box=1077,764,1405,881 size=700x250 on=page.jpg
2026-12-02 19:28:30 UTC  APPLY  places=7 changed=5 page_sha256=365d6cd81fcac4053be12e45e5dc5de203cdf821abf8db9df1c6915f22ce809a answers_sha256=71fde25cb8f838c04c07947ada6e5a052225635bb410c5a4856584f9451710a9 unknown_commands=0
2026-12-02 19:28:31 UTC  DONE  all conditions hold
```
