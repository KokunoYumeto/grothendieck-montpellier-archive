# How the run worked: Q25_11_25_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_11_25_050

Page: cote 25, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 16:15:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:09 UTC  PLACES  places=4 pictures=7 his=0 placed_by_map=37
2026-12-03 15:57:59 UTC  CROP  P08 P08_c01.jpg scan_box=991,348,1088,405 size=700x411
2026-12-03 15:58:00 UTC  CROP  P15 P15_c01.jpg scan_box=924,709,1016,768 size=700x449
2026-12-03 15:58:00 UTC  CROP  P22 P22_c01.jpg scan_box=239,1055,518,1133 size=700x196
2026-12-03 15:58:00 UTC  CROP  P25 P25_c01.jpg scan_box=885,1204,1084,1263 size=700x208
2026-12-03 15:58:00 UTC  CROP  X01 X01_c01.jpg scan_box=1399,131,1561,190 size=700x255 on=G01
2026-12-03 15:58:01 UTC  CROP  X02 X02_c01.jpg scan_box=805,212,966,269 size=700x248 on=G01
2026-12-03 15:58:47 UTC  READINGS  places=4 letters=4 seen_sha256=054534c4a11d4b38ce52496855e80674f238cac5759a75fe197bfb315f7eb878
2026-12-03 16:00:45 UTC  CROP  X03 X03_c01.jpg scan_box=240,1051,518,1096 size=700x113 on=G04
2026-12-03 16:00:45 UTC  CROP  X04 X04_c01.jpg scan_box=346,1076,522,1128 size=700x207 on=G04
2026-12-03 16:00:45 UTC  CROP  X05 X05_c01.jpg scan_box=805,172,1030,262 size=700x280 on=G01
2026-12-03 16:00:45 UTC  CROP  X06 X06_c01.jpg scan_box=1360,490,1445,543 size=700x436 on=G02
2026-12-03 16:00:46 UTC  CROP  X07 X07_c01.jpg scan_box=1358,992,1565,1054 size=700x210 on=G04
2026-12-03 16:06:24 UTC  APPLY  places=4 changed=11 page_sha256=34eecc96f8dc5c1ac224e974059f553273c3806f7c6f86ad27061876c89e5531 answers_sha256=bd5b6a633f87e685d514a24f76c5db1ec294b6975ed24b727a3d919b278cd78a unknown_commands=0
2026-12-03 16:07:23 UTC  CROP  X08 X08_c01.jpg scan_box=947,491,1072,548 size=700x319 on=G02
2026-12-03 16:08:18 UTC  APPLY  places=4 changed=12 page_sha256=7eeacb30f11e13eeda78cc34cc1696ba432571fb739d32726f3d34fc522518f9 answers_sha256=bd5b6a633f87e685d514a24f76c5db1ec294b6975ed24b727a3d919b278cd78a unknown_commands=0
2026-12-03 16:10:41 UTC  APPLY  places=4 changed=12 page_sha256=7eeacb30f11e13eeda78cc34cc1696ba432571fb739d32726f3d34fc522518f9 answers_sha256=bd5b6a633f87e685d514a24f76c5db1ec294b6975ed24b727a3d919b278cd78a unknown_commands=0
2026-12-03 16:10:41 UTC  DONE  all conditions hold
2026-12-03 16:15:01 UTC  DONE  all conditions hold
```
