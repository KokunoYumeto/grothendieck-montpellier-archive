# How the run worked: Q157x2_87_157-2_436

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_87_157-2_436

Page: cote 157-2, scan 436. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:42 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=14
2026-12-03 15:58:01 UTC  CROP  P01 P01_c01.jpg scan_box=1423,72,1512,126 size=700x425
2026-12-03 15:58:02 UTC  CROP  P04 P04_c01.jpg scan_box=558,434,697,506 size=700x363
2026-12-03 15:58:02 UTC  CROP  P06 P06_c01.jpg scan_box=757,549,1126,681 size=700x250
2026-12-03 15:58:03 UTC  CROP  P08 P08_c01.jpg scan_box=282,1488,368,1564 size=700x619
2026-12-03 15:58:03 UTC  CROP  P09 P09_c01.jpg scan_box=1063,1367,1179,1498 size=620x700
2026-12-03 15:58:04 UTC  CROP  P12 P12_c01.jpg scan_box=903,1956,1134,2057 size=700x306 on=G04
2026-12-03 15:58:05 UTC  CROP  P14 P14_c01.jpg scan_box=604,2264,890,2341 size=700x188
2026-12-03 15:58:05 UTC  CROP  P14 P14_c02.jpg scan_box=1004,2255,1220,2334 size=700x256
2026-12-03 15:58:06 UTC  CROP  X01 X01_c01.jpg scan_box=551,1351,999,1452 size=700x158 on=G03
2026-12-03 15:59:25 UTC  READINGS  places=7 letters=7 seen_sha256=e750679d527134805c9782ca9722a3ef77ded80110ef63de6e23de67e40dd1e3
2026-12-03 16:00:29 UTC  CROP  P06 P06_c02.jpg scan_box=520,577,858,691 size=700x236
2026-12-03 16:00:29 UTC  CROP  X02 X02_c01.jpg scan_box=1325,1513,1567,1585 size=700x208 on=G03
2026-12-03 16:01:57 UTC  APPLY  places=7 changed=8 page_sha256=f8db827e3ca655ec6f78b9082b558b3082c77c61a0ecf82dfe077f7b3e2bac26 answers_sha256=7a610d2c5319e7b770945063608d1ca671bc45103b55e45fd81bc4f7d099269b unknown_commands=0
2026-12-03 16:01:57 UTC  DONE  all conditions hold
2026-12-03 16:11:10 UTC  APPLY-STOPPED  row P08: confidence is ''; write high, medium or low.
2026-12-03 16:11:19 UTC  APPLY  places=7 changed=8 page_sha256=dac9e1b5ba329e06b59cafc966f1ada46685baf4ae6ac6ee46e42008643e4181 answers_sha256=85d61fd5b2e24177766a693bd54747674b70af92b7237ed2287bf393e21cdbdc unknown_commands=0
2026-12-03 16:11:19 UTC  DONE  all conditions hold
2026-12-03 16:12:57 UTC  DONE  all conditions hold
```
