# How the run worked: Q157x4_62_157-4_313

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_62_157-4_313

Page: cote 157-4, scan 313. Written by tools/done.py from out/progress.log, 2026-12-03 17:23:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:19:54 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=11
2026-12-03 17:20:21 UTC  CROP  P03 P03_c01.jpg scan_box=610,711,853,827 size=700x334
2026-12-03 17:20:22 UTC  CROP  P04 P04_c01.jpg scan_box=1279,736,1400,847 size=700x642
2026-12-03 17:20:22 UTC  CROP  P07 P07_c01.jpg scan_box=785,1142,1299,1262 size=700x163 on=G02
2026-12-03 17:20:22 UTC  CROP  P08 P08_c01.jpg scan_box=693,1468,863,1592 size=700x511
2026-12-03 17:20:22 UTC  CROP  P09 P09_c01.jpg scan_box=1109,1453,1311,1545 size=700x319
2026-12-03 17:21:17 UTC  READINGS  places=5 letters=5 seen_sha256=5331b7d50f1298deb38a707a4caba0d7f552819dd482e7f765f0ace27d903553
2026-12-03 17:21:59 UTC  CROP  X01 X01_c01.jpg scan_box=1104,234,1327,345 size=700x348 on=G01
2026-12-03 17:21:59 UTC  CROP  X02 X02_c01.jpg scan_box=248,952,610,1073 size=700x234 on=G01
2026-12-03 17:22:50 UTC  APPLY  places=5 changed=5 page_sha256=26b8767f41a3c45b4b11b4375468a2ee670d4ee21c72cecf33ba0516812f23fd answers_sha256=fbe5512095686003c58c59a8170e80e6a6bc50b5138b51674eb2c2c83c8c5730 unknown_commands=0
2026-12-03 17:22:50 UTC  DONE  all conditions hold
2026-12-03 17:23:24 UTC  DONE  all conditions hold
```
