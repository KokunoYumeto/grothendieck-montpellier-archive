# How the run worked: Q157x3_26_157-3_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_26_157-3_128

Page: cote 157-3, scan 128. Written by tools/done.py from out/progress.log, 2026-12-03 18:20:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:16:16 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=19
2026-12-03 18:17:08 UTC  CROP  P08 P08_c01.jpg scan_box=1228,667,1471,742 size=700x216
2026-12-03 18:17:08 UTC  CROP  P09 P09_c01.jpg scan_box=267,1059,381,1115 size=700x344
2026-12-03 18:17:08 UTC  CROP  P12 P12_c01.jpg scan_box=555,1202,783,1266 size=700x196
2026-12-03 18:17:09 UTC  CROP  P12 P12_c02.jpg scan_box=721,1139,849,1195 size=700x306
2026-12-03 18:17:09 UTC  CROP  P13 P13_c01.jpg scan_box=779,1187,1141,1250 size=700x122
2026-12-03 18:17:09 UTC  CROP  P14 P14_c01.jpg scan_box=727,1586,805,1639 size=700x476
2026-12-03 18:17:09 UTC  CROP  P17 P17_c01.jpg scan_box=1223,2023,1352,2107 size=700x456
2026-12-03 18:17:09 UTC  CROP  P19 P19_c01.jpg scan_box=1437,2119,1620,2200 size=700x310
2026-12-03 18:18:19 UTC  READINGS  places=7 letters=7 seen_sha256=39384270abc73818386b2f8c1e8f216f5e93e31e18977482abf43c03dc7c58cb
2026-12-03 18:19:43 UTC  CROP  X02 X02_c01.jpg scan_box=778,1185,1095,1249 size=700x141 on=G04
2026-12-03 18:20:43 UTC  APPLY  places=7 changed=6 page_sha256=57e948d4f35ee9e9daca6ab5c52fe9cf58330df8839a2a4bfa9f7c3ddba76c2b answers_sha256=231769c7449a2bcdf5c8f0132519aa564d4176160d0520652eaab83d85fd338e unknown_commands=0
2026-12-03 18:20:43 UTC  DONE  all conditions hold
```
