# How the run worked: Q157x2_29_157-2_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_29_157-2_144

Page: cote 157-2, scan 144. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:23:57 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=11
2026-12-03 16:24:41 UTC  CROP  P01 P01_c01.jpg scan_box=1547,92,1649,183 size=700x625
2026-12-03 16:24:42 UTC  CROP  P02 P02_c01.jpg scan_box=1474,268,1583,347 size=700x507
2026-12-03 16:24:42 UTC  CROP  P03 P03_c01.jpg scan_box=877,341,954,439 size=550x700
2026-12-03 16:24:42 UTC  CROP  P04 P04_c01.jpg scan_box=1091,324,1239,445 size=700x572
2026-12-03 16:24:42 UTC  CROP  P07 P07_c01.jpg scan_box=531,790,973,908 size=700x187
2026-12-03 16:24:42 UTC  CROP  P07 P07_c02.jpg scan_box=1332,780,1627,1089 size=668x700
2026-12-03 16:24:43 UTC  CROP  P08 P08_c01.jpg scan_box=907,1276,1557,1391 size=700x124
2026-12-03 16:24:43 UTC  CROP  P09 P09_c01.jpg scan_box=985,1395,1272,1463 size=700x166
2026-12-03 16:24:43 UTC  CROP  P10 P10_c01.jpg scan_box=685,1909,842,1995 size=700x383
2026-12-03 16:24:43 UTC  CROP  P11 P11_c01.jpg scan_box=1301,1915,1545,1993 size=700x224
2026-12-03 16:25:30 UTC  CROP  P07 P07_c03.jpg scan_box=970,781,1327,888 size=700x210
2026-12-03 16:25:44 UTC  READINGS  places=9 letters=9 seen_sha256=54f1f8ed1f95224ba42f4d562a89339f5e80784ca4099034581c87de4c2facbc
2026-12-03 16:26:35 UTC  CROP  X01 X01_c01.jpg scan_box=920,182,1169,257 size=700x211 on=G01
2026-12-03 16:27:20 UTC  APPLY  places=9 changed=8 page_sha256=1407fc23a610860544a1ae54d6d467fb0a9c2edfc9ef66f87bd52a0fff73fc4c answers_sha256=2a9975602a5fb212327c8d56e078b32db2dcb51f9f5173b00998330a3fe83aad unknown_commands=0
2026-12-03 16:27:20 UTC  DONE  all conditions hold
```
