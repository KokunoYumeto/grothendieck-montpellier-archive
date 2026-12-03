# How the run worked: Q157x1_40_157-1_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_40_157-1_203

Page: cote 157-1, scan 203. Written by tools/done.py from out/progress.log, 2026-12-03 16:47:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:27:21 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=29
2026-12-03 16:28:00 UTC  CROP  P05 P05_c01.jpg scan_box=1011,244,1176,319 size=700x318
2026-12-03 16:28:00 UTC  CROP  P11 P11_c01.jpg scan_box=475,642,627,739 size=700x447
2026-12-03 16:28:00 UTC  CROP  P17 P17_c01.jpg scan_box=1302,849,1622,944 size=700x208
2026-12-03 16:28:00 UTC  CROP  P20 P20_c01.jpg scan_box=1164,1085,1349,1213 size=700x484
2026-12-03 16:28:00 UTC  CROP  P22 P22_c01.jpg scan_box=1051,1200,1358,1307 size=700x244
2026-12-03 16:28:00 UTC  CROP  X01 X01_c01.jpg scan_box=1044,1314,1155,1381 size=700x423 on=G03
2026-12-03 16:28:01 UTC  CROP  X02 X02_c01.jpg scan_box=565,1410,836,1506 size=700x248 on=G03
2026-12-03 16:28:01 UTC  CROP  X03 X03_c01.jpg scan_box=1223,1658,1445,1753 size=700x300 on=G03
2026-12-03 16:28:01 UTC  CROP  X04 X04_c01.jpg scan_box=802,1811,915,1884 size=700x452 on=G03
2026-12-03 16:28:49 UTC  READINGS  places=5 letters=5 seen_sha256=140521b13e6b49da8f5a6b7a938ff9611ef90f4a8c5f92705c1010711e629d2a
2026-12-03 16:30:59 UTC  APPLY  places=5 changed=8 page_sha256=4642fc7626b247033286e3d68dc0125580847d644ab4ae3d93c147983ebba03c answers_sha256=39e9d7517268360a3f4d956e4595b93604d01ff77978fd6799ccf6cf555e248f unknown_commands=0
2026-12-03 16:31:00 UTC  DONE  all conditions hold
2026-12-03 16:47:22 UTC  APPLY  places=5 changed=8 page_sha256=4642fc7626b247033286e3d68dc0125580847d644ab4ae3d93c147983ebba03c answers_sha256=39e9d7517268360a3f4d956e4595b93604d01ff77978fd6799ccf6cf555e248f unknown_commands=0
2026-12-03 16:47:22 UTC  DONE  all conditions hold
2026-12-03 16:47:50 UTC  DONE  all conditions hold
```
