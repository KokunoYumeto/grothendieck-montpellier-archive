# How the run worked: Q157x3_24_157-3_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_24_157-3_117

Page: cote 157-3, scan 117. Written by tools/done.py from out/progress.log, 2026-12-03 17:00:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:57:10 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-03 16:58:16 UTC  CROP  P01 P01_c01.jpg scan_box=226,101,373,179 size=700x371
2026-12-03 16:58:16 UTC  CROP  P02 P02_c01.jpg scan_box=1186,41,1430,165 size=700x356
2026-12-03 16:58:16 UTC  CROP  P03 P03_c01.jpg scan_box=245,176,426,263 size=700x336
2026-12-03 16:58:17 UTC  CROP  P07 P07_c01.jpg scan_box=547,1055,900,1198 size=700x284
2026-12-03 16:58:17 UTC  CROP  P07 P07_c02.jpg scan_box=859,1175,1306,1277 size=700x160
2026-12-03 16:58:17 UTC  CROP  P07 P07_c03.jpg scan_box=1017,1269,1483,1369 size=700x150
2026-12-03 16:58:17 UTC  CROP  P08 P08_c01.jpg scan_box=565,1403,649,1485 size=700x683
2026-12-03 16:58:18 UTC  CROP  P10 P10_c01.jpg scan_box=1200,1485,1631,1592 size=700x174
2026-12-03 16:58:18 UTC  CROP  P10 P10_c02.jpg scan_box=392,1511,1139,1641 size=700x122
2026-12-03 16:58:18 UTC  CROP  P11 P11_c01.jpg scan_box=321,1655,649,1751 size=700x205
2026-12-03 16:58:18 UTC  CROP  P12 P12_c01.jpg scan_box=687,1652,919,1732 size=700x241
2026-12-03 16:58:18 UTC  CROP  P14 P14_c01.jpg scan_box=447,1816,836,1932 size=700x209
2026-12-03 16:58:19 UTC  CROP  P14 P14_c02.jpg scan_box=1336,1773,1634,1883 size=700x258
2026-12-03 16:58:19 UTC  CROP  P15 P15_c01.jpg scan_box=1399,2054,1511,2120 size=700x412 on=G05
2026-12-03 16:58:19 UTC  CROP  X01 X01_c01.jpg scan_box=947,1637,1059,1721 size=700x525 on=G04
2026-12-03 16:58:58 UTC  READINGS  places=10 letters=10 seen_sha256=457fdc7427719d64930ce3e516a7a5b7b925357c36f61fdbea1573996d63ce4d
2026-12-03 17:00:32 UTC  APPLY  places=10 changed=9 page_sha256=96076e92dcd794092cfd6f0843988432a5e1f2fa37aec6d0cf757dd5ef3ad43b answers_sha256=9f46f3b655f76301afd68742a42af9bf5251747e27373d446d2554462cd560cc unknown_commands=0
2026-12-03 17:00:32 UTC  DONE  all conditions hold
```
