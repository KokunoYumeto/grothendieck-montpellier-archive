# How the run worked: Q157x4_43_157-4_218

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_43_157-4_218

Page: cote 157-4, scan 218. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:13:35 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=35
2026-12-03 17:14:22 UTC  CROP  P02 P02_c01.jpg scan_box=1463,214,1657,291 size=700x278
2026-12-03 17:14:22 UTC  CROP  P04 P04_c01.jpg scan_box=1163,270,1635,358 size=700x131
2026-12-03 17:14:22 UTC  CROP  P04 P04_c02.jpg scan_box=397,371,568,455 size=700x344
2026-12-03 17:14:22 UTC  CROP  P05 P05_c01.jpg scan_box=1331,346,1650,453 size=700x235
2026-12-03 17:14:22 UTC  CROP  P13 P13_c01.jpg scan_box=1425,643,1645,769 size=700x401
2026-12-03 17:14:22 UTC  CROP  P16 P16_c01.jpg scan_box=960,903,1100,993 size=700x450
2026-12-03 17:14:23 UTC  CROP  P20 P20_c01.jpg scan_box=286,1230,582,1328 size=700x232
2026-12-03 17:14:23 UTC  CROP  P28 P28_c01.jpg scan_box=1342,1576,1597,1672 size=700x264
2026-12-03 17:14:23 UTC  CROP  P30 P30_c01.jpg scan_box=653,1777,796,1883 size=700x519
2026-12-03 17:14:23 UTC  CROP  P32 P32_c01.jpg scan_box=713,1983,874,2048 size=700x283 on=G04
2026-12-03 17:14:23 UTC  CROP  P32 P32_c02.jpg scan_box=884,1897,1241,2032 size=700x265 on=G04
2026-12-03 17:14:23 UTC  CROP  X01 X01_c01.jpg scan_box=770,538,1054,649 size=700x274 on=G01
2026-12-03 17:15:19 UTC  READINGS  places=9 letters=9 seen_sha256=b3d7a2f2b6c0fa15697ec0bacd478ef0f4f4429695ae2656fe9e719365ec859b
2026-12-03 17:18:47 UTC  APPLY  places=9 changed=7 page_sha256=318f017eaa437b2b3680204bdffe01cdc89a2a940372cee0013ec2ec4dcbe5d7 answers_sha256=9c85e146d45853d47ce7cdcdc0ec2a7cd1e048b2f3efbea3ea6c129c58573586 unknown_commands=0
2026-12-03 17:18:47 UTC  DONE  all conditions hold
2026-12-03 17:19:17 UTC  DONE  all conditions hold
```
