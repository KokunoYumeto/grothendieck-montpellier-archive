# How the run worked: N34_20_34_207

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_20_34_207

Page: cote 34, scan 207. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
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
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:52:41 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=8
2026-12-01 17:54:31 UTC  CROP  P03 P03_c01.jpg scan_box=1294,106,1727,244 size=700x223 on=page.jpg
2026-12-01 17:54:31 UTC  CROP  P04 P04_c01.jpg scan_box=1204,250,1719,518 size=700x364
2026-12-01 17:54:32 UTC  CROP  P07 P07_c01.jpg scan_box=368,560,757,671 size=700x200
2026-12-01 17:54:32 UTC  CROP  P07 P07_c02.jpg scan_box=781,560,1269,676 size=700x166
2026-12-01 17:54:32 UTC  CROP  P10 P10_c01.jpg scan_box=290,1119,639,1210 size=700x183
2026-12-01 17:54:32 UTC  CROP  P16 P16_c01.jpg scan_box=759,1480,882,1543 size=700x359
2026-12-01 17:54:33 UTC  CROP  P21 P21_c01.jpg scan_box=1074,827,1707,1036 size=700x231
2026-12-01 17:54:33 UTC  CROP  P21 P21_c02.jpg scan_box=1089,1174,1719,1533 size=700x399
2026-12-01 17:54:33 UTC  CROP  P24 P24_c01.jpg scan_box=956,1674,1385,1836 size=700x264
2026-12-01 17:54:33 UTC  CROP  P24 P24_c02.jpg scan_box=1353,1674,1727,1844 size=700x318
2026-12-01 17:56:39 UTC  READINGS  places=7 letters=11 seen_sha256=17307502f6a048ac09c79ccdf1062f62c09d1ceaf7f114934956aac5da4de761
2026-12-01 17:58:04 UTC  CROP  P21 P21_c03.jpg scan_box=874,300,1029,378 size=700x352 on=G01
2026-12-01 17:59:34 UTC  APPLY  places=7 changed=5 page_sha256=df952331190bbcc36896b6f64c5b526580e98773e1c98b17d460eeb9cc24d369 answers_sha256=d3bf64ce4575242bca8e6a6cebefee1dedb14df5d0aff5a95b8e8e9bde3b5d27 unknown_commands=0
2026-12-01 17:59:34 UTC  DONE  all conditions hold
2026-12-01 18:08:58 UTC  DONE  all conditions hold
```
