# How the run worked: Q157x5a_05_157-5_553

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_05_157-5_553

Page: cote 157-5, scan 553. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:26 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=15
2026-12-03 15:40:16 UTC  CROP  P01 P01_c01.jpg scan_box=331,253,392,330 size=555x700
2026-12-03 15:40:16 UTC  CROP  P02 P02_c01.jpg scan_box=512,349,591,418 size=700x611
2026-12-03 15:40:17 UTC  CROP  P03 P03_c01.jpg scan_box=1081,321,1206,388 size=700x375
2026-12-03 15:40:18 UTC  CROP  P05 P05_c01.jpg scan_box=1137,1092,1309,1196 size=700x423
2026-12-03 15:40:18 UTC  CROP  P06 P06_c01.jpg scan_box=991,1264,1300,1417 size=700x347
2026-12-03 15:40:18 UTC  CROP  P08 P08_c01.jpg scan_box=386,1673,497,1761 size=700x555
2026-12-03 15:40:19 UTC  CROP  P09 P09_c01.jpg scan_box=1041,1587,1167,1700 size=700x628
2026-12-03 15:40:19 UTC  CROP  P10 P10_c01.jpg scan_box=1196,1590,1359,1688 size=700x421
2026-12-03 15:40:19 UTC  CROP  P11 P11_c01.jpg scan_box=153,1759,286,1914 size=601x700
2026-12-03 15:40:20 UTC  CROP  P12 P12_c01.jpg scan_box=668,1881,906,1976 size=700x279
2026-12-03 15:40:20 UTC  CROP  P13 P13_c01.jpg scan_box=1381,1888,1547,2008 size=700x506
2026-12-03 15:40:20 UTC  CROP  P14 P14_c01.jpg scan_box=838,2030,1201,2146 size=700x224
2026-12-03 15:40:21 UTC  CROP  P15 P15_c01.jpg scan_box=1133,2201,1320,2319 size=700x442
2026-12-03 15:41:07 UTC  READINGS  places=13 letters=13 seen_sha256=1b459907718f2d70d79ad7c1875774ce2ed83a520e941b76b980fde223dcafba
2026-12-03 15:41:46 UTC  CROP  P11 P11_c02.jpg scan_box=249,1795,507,1907 size=700x304
2026-12-03 15:41:46 UTC  CROP  P15 P15_c02.jpg scan_box=1214,1923,1367,2011 size=700x403
2026-12-03 15:44:08 UTC  APPLY  places=13 changed=12 page_sha256=b3622d339fdcd15b54f2770ba055a94d11f8b1cca4341308317c7b155db0a130 answers_sha256=8d1448f6c1dd58fdd59380a86ea61b4cc56ae5c4ccbd825112eb593b35b8533b unknown_commands=0
2026-12-03 15:44:08 UTC  DONE  all conditions hold
2026-12-03 15:53:42 UTC  DONE  all conditions hold
```
