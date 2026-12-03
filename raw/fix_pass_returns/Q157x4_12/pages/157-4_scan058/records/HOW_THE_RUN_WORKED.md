# How the run worked: Q157x4_12_157-4_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_12_157-4_058

Page: cote 157-4, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:59 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-03 15:47:12 UTC  CROP  P01 P01_c01.jpg scan_box=635,152,731,238 size=700x627
2026-12-03 15:47:12 UTC  CROP  P02 P02_c01.jpg scan_box=1201,241,1438,335 size=700x278
2026-12-03 15:47:12 UTC  CROP  P03 P03_c01.jpg scan_box=1391,345,1650,461 size=700x314
2026-12-03 15:47:13 UTC  CROP  P04 P04_c01.jpg scan_box=539,653,680,767 size=700x566
2026-12-03 15:47:13 UTC  CROP  P05 P05_c01.jpg scan_box=908,746,1034,827 size=700x450
2026-12-03 15:47:13 UTC  CROP  P06 P06_c01.jpg scan_box=203,1126,425,1237 size=700x350
2026-12-03 15:47:13 UTC  CROP  P07 P07_c01.jpg scan_box=867,1063,1157,1172 size=700x263
2026-12-03 15:47:14 UTC  CROP  P08 P08_c01.jpg scan_box=1462,1043,1583,1158 size=700x665
2026-12-03 15:47:14 UTC  CROP  P09 P09_c01.jpg scan_box=1288,1168,1466,1252 size=700x330
2026-12-03 15:47:14 UTC  CROP  P10 P10_c01.jpg scan_box=552,1494,747,1606 size=700x402
2026-12-03 15:47:14 UTC  CROP  P11 P11_c01.jpg scan_box=469,1612,566,1712 size=679x700
2026-12-03 15:47:15 UTC  CROP  P12 P12_c01.jpg scan_box=192,1724,492,1820 size=700x224
2026-12-03 15:47:15 UTC  CROP  P15 P15_c01.jpg scan_box=564,1948,816,2045 size=700x269
2026-12-03 15:47:15 UTC  CROP  P19 P19_c01.jpg scan_box=15,183,447,894 size=425x700
2026-12-03 15:49:16 UTC  READINGS  places=14 letters=14 seen_sha256=a76057a2ac6a4e3d53201bf29eb1b48cac39c748d56319b3e6948946334cf150
2026-12-03 15:51:36 UTC  CROP  P19 P19_c02.jpg scan_box=15,618,112,758 size=485x700
2026-12-03 15:51:37 UTC  CROP  P19 P19_c03.jpg scan_box=203,283,427,579 size=530x700
2026-12-03 15:53:08 UTC  APPLY  places=14 changed=10 page_sha256=679773808664ef4df6347ab45664dee235445383dab226d648d8961affbba6c2 answers_sha256=765f4177ab946e67babf71d1620c14eb6e7589e5760d768f131d486df2a1044d unknown_commands=0
2026-12-03 15:53:08 UTC  DONE  all conditions hold
```
