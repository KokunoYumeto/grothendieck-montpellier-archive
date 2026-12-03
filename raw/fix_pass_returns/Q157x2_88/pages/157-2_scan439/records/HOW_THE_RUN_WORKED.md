# How the run worked: Q157x2_88_157-2_439

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_88_157-2_439

Page: cote 157-2, scan 439. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:14 UTC.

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
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:41 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=13
2026-12-03 15:26:45 UTC  CROP  P03 P03_c01.jpg scan_box=415,250,508,314 size=700x482
2026-12-03 15:26:45 UTC  CROP  P05 P05_c01.jpg scan_box=641,386,1021,467 size=700x149
2026-12-03 15:26:45 UTC  CROP  P07 P07_c01.jpg scan_box=1142,660,1375,742 size=700x246
2026-12-03 15:26:46 UTC  CROP  P08 P08_c01.jpg scan_box=633,875,733,996 size=579x700
2026-12-03 15:26:46 UTC  CROP  P09 P09_c01.jpg scan_box=406,1104,651,1193 size=700x254
2026-12-03 15:26:46 UTC  CROP  P10 P10_c01.jpg scan_box=954,1307,1545,1440 size=700x158
2026-12-03 15:26:47 UTC  CROP  P10 P10_c02.jpg scan_box=436,1222,802,1495 size=700x522
2026-12-03 15:26:47 UTC  CROP  P11 P11_c01.jpg scan_box=1103,1462,1613,1551 size=700x122
2026-12-03 15:26:47 UTC  CROP  P12 P12_c01.jpg scan_box=999,1532,1128,1616 size=700x456
2026-12-03 15:26:48 UTC  CROP  X01 X01_c01.jpg scan_box=717,1673,885,1749 size=700x317 on=G04
2026-12-03 15:27:35 UTC  READINGS  places=8 letters=8 seen_sha256=46266309ffb4e738da52aba2edf126f944cf6befec9a64f7b75a0fb984c78329
2026-12-03 15:28:04 UTC  CROP  P11 P11_c02.jpg scan_box=272,1523,507,1688 size=700x491
2026-12-03 15:28:57 UTC  APPLY  places=8 changed=7 page_sha256=03d1877c1cd261e9c6cb05984ccba96920670f8be5bc794d21c41dbb277ef18e answers_sha256=bc183be28765d04aa16a4c13b86a47e4b6a3cfb28efcc0bae0b84d9491226838 unknown_commands=1
2026-12-03 15:28:57 UTC  DONE  all conditions hold
2026-12-03 15:30:13 UTC  APPLY  places=8 changed=7 page_sha256=f5cc8ed3e5a15772e8de5e19b2febf1e3a193c631507dc830a9fe35fc6a0f99c answers_sha256=cda74291875aee995b539e4ebf8392714eb448e8285e1c28b80761810da56fbc unknown_commands=0
2026-12-03 15:30:14 UTC  DONE  all conditions hold
```
