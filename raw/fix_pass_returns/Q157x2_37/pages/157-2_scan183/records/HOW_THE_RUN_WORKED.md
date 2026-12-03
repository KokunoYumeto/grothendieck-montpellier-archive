# How the run worked: Q157x2_37_157-2_183

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_37_157-2_183

Page: cote 157-2, scan 183. Written by tools/done.py from out/progress.log, 2026-12-03 18:39:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:35:34 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=24
2026-12-03 18:36:08 UTC  CROP  P03 P03_c01.jpg scan_box=624,334,708,402 size=700x567
2026-12-03 18:36:08 UTC  CROP  P04 P04_c01.jpg scan_box=708,327,975,417 size=700x236
2026-12-03 18:36:08 UTC  CROP  P05 P05_c01.jpg scan_box=1337,480,1539,575 size=700x329
2026-12-03 18:36:08 UTC  CROP  P08 P08_c01.jpg scan_box=511,820,744,896 size=700x228
2026-12-03 18:36:08 UTC  CROP  P12 P12_c01.jpg scan_box=196,1439,380,1524 size=700x323
2026-12-03 18:36:08 UTC  CROP  P15 P15_c01.jpg scan_box=1274,1484,1377,1562 size=700x530
2026-12-03 18:36:09 UTC  CROP  P20 P20_c01.jpg scan_box=378,1864,487,1957 size=700x597
2026-12-03 18:36:09 UTC  CROP  P24 P24_c01.jpg scan_box=1189,2175,1567,2270 size=700x176
2026-12-03 18:37:03 UTC  CROP  P05 P05_c02.jpg scan_box=947,495,1151,584 size=700x305
2026-12-03 18:37:04 UTC  CROP  P01 P01_c01.jpg scan_box=308,250,489,338 size=700x340 on=G01
2026-12-03 18:37:45 UTC  READINGS  places=8 letters=8 seen_sha256=e37d16d5372a395f5f88e7ca367d1a5f12955ad624693f5ed9ff587cbb45ed1a
2026-12-03 18:38:51 UTC  CROP  X01 X01_c01.jpg scan_box=629,32,829,96 size=700x224 on=page.jpg
2026-12-03 18:39:44 UTC  APPLY  places=8 changed=6 page_sha256=aeddb7122fe049a3140d76ded8ad2c70d8269efe97775aad5d9b16fcf508ddfc answers_sha256=600fa5431f850f87e030cac527e5de378847e038bf50e0ec36e4b915ff89fe92 unknown_commands=0
2026-12-03 18:39:44 UTC  DONE  all conditions hold
```
