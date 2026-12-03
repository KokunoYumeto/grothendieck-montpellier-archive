# How the run worked: Q157x4_43_157-4_216

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_43_157-4_216

Page: cote 157-4, scan 216. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:06:38 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=29
2026-12-03 17:07:10 UTC  CROP  P04 P04_c01.jpg scan_box=545,465,902,592 size=700x249
2026-12-03 17:07:10 UTC  CROP  P05 P05_c01.jpg scan_box=1210,440,1435,532 size=700x286
2026-12-03 17:07:10 UTC  CROP  P10 P10_c01.jpg scan_box=1426,763,1519,825 size=700x467
2026-12-03 17:07:10 UTC  CROP  P12 P12_c01.jpg scan_box=1182,911,1361,992 size=700x317
2026-12-03 17:07:11 UTC  CROP  P18 P18_c01.jpg scan_box=1375,1389,1526,1488 size=700x459
2026-12-03 17:07:11 UTC  CROP  P20 P20_c01.jpg scan_box=1119,1607,1437,1749 size=700x313
2026-12-03 17:07:11 UTC  CROP  P28 P28_c01.jpg scan_box=524,2207,704,2297 size=700x350
2026-12-03 17:07:11 UTC  CROP  X01 X01_c01.jpg scan_box=1016,504,1203,572 size=700x255 on=G01
2026-12-03 17:07:12 UTC  CROP  X02 X02_c01.jpg scan_box=1267,583,1482,667 size=700x273 on=G02
2026-12-03 17:07:57 UTC  READINGS  places=7 letters=7 seen_sha256=a822083e89eb745458066fe1da43d53780876b0b96e1efbba5e1b5eac335e760
2026-12-03 17:09:13 UTC  APPLY  places=7 changed=7 page_sha256=723d965fa8cd3f52fd0f1509c51316fd9785d3ab9947ac30d80b869ddde71dd5 answers_sha256=7fc0cd73a4d4cf3fb61837f5bef77f576a3d331af2c07ed83b3d63e2a412d6a5 unknown_commands=0
2026-12-03 17:09:13 UTC  DONE  all conditions hold
2026-12-03 17:19:17 UTC  DONE  all conditions hold
```
