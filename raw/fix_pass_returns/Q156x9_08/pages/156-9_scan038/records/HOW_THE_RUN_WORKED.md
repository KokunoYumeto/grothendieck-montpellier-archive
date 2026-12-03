# How the run worked: Q156x9_08_156-9_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_08_156-9_038

Page: cote 156-9, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:07 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=12
2026-12-03 15:25:51 UTC  CROP  P01 P01_c01.jpg scan_box=242,108,603,236 size=700x248
2026-12-03 15:25:51 UTC  CROP  P02 P02_c01.jpg scan_box=589,379,688,468 size=700x629
2026-12-03 15:25:52 UTC  CROP  P03 P03_c01.jpg scan_box=417,591,673,684 size=700x254
2026-12-03 15:25:52 UTC  CROP  P05 P05_c01.jpg scan_box=272,683,709,831 size=700x237
2026-12-03 15:25:52 UTC  CROP  P05 P05_c02.jpg scan_box=708,667,1180,802 size=700x200
2026-12-03 15:25:53 UTC  CROP  P06 P06_c01.jpg scan_box=602,867,1170,1007 size=700x173
2026-12-03 15:25:53 UTC  CROP  P08 P08_c01.jpg scan_box=600,1312,702,1383 size=700x487
2026-12-03 15:25:54 UTC  CROP  P09 P09_c01.jpg scan_box=279,1544,561,1659 size=700x285
2026-12-03 15:25:54 UTC  CROP  P10 P10_c01.jpg scan_box=958,1814,1163,1922 size=700x369
2026-12-03 15:25:54 UTC  CROP  P12 P12_c01.jpg scan_box=1287,1997,1494,2079 size=700x277
2026-12-03 15:26:42 UTC  READINGS  places=9 letters=15 seen_sha256=3a85d21e25cfe65ef79d4f27d9c4d6d79c6a61ac184587811dcd359141986db0
2026-12-03 15:27:48 UTC  CROP  P03 P03_c02.jpg scan_box=709,588,958,673 size=700x239
2026-12-03 15:28:42 UTC  APPLY  places=9 changed=5 page_sha256=9b9801541ffc84b4ab4523aef7837b39cc3e8f492e9391d2ba33ac083c49a212 answers_sha256=9a680d9572f5ee76ded79d741e0c52039f8840874fbb001107b29004bf5e7d98 unknown_commands=0
2026-12-03 15:28:42 UTC  DONE  all conditions hold
```
