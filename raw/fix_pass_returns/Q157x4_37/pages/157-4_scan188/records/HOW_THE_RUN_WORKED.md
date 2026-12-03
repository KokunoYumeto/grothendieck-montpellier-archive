# How the run worked: Q157x4_37_157-4_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_37_157-4_188

Page: cote 157-4, scan 188. Written by tools/done.py from out/progress.log, 2026-12-03 19:29:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:19:28 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=15
2026-12-03 19:21:08 UTC  CROP  P04 P04_c01.jpg scan_box=1179,348,1281,434 size=700x590
2026-12-03 19:21:09 UTC  CROP  P04 P04_c02.jpg scan_box=1454,346,1558,434 size=700x592
2026-12-03 19:21:09 UTC  CROP  P05 P05_c01.jpg scan_box=88,648,305,880 size=655x700 on=G02
2026-12-03 19:21:09 UTC  CROP  P05 P05_c02.jpg scan_box=334,758,720,880 size=700x221 on=G02
2026-12-03 19:21:09 UTC  CROP  P08 P08_c01.jpg scan_box=532,918,645,1027 size=700x675
2026-12-03 19:21:09 UTC  CROP  P10 P10_c01.jpg scan_box=255,1226,815,1344 size=700x148 on=G03
2026-12-03 19:21:09 UTC  CROP  P11 P11_c01.jpg scan_box=550,1322,715,1406 size=700x356 on=G03
2026-12-03 19:21:09 UTC  CROP  P12 P12_c01.jpg scan_box=1400,1327,1648,1436 size=700x308
2026-12-03 19:21:10 UTC  CROP  P13 P13_c01.jpg scan_box=273,1510,542,1667 size=700x409
2026-12-03 19:21:10 UTC  CROP  P15 P15_c01.jpg scan_box=628,2212,1249,2358 size=700x165
2026-12-03 19:22:32 UTC  READINGS  places=8 letters=8 seen_sha256=964c20350adfc6bd0008b70cddbe4a6138dd35603348ad78cbb456b10bdd46ae
2026-12-03 19:24:11 UTC  CROP  P05 P05_c03.jpg scan_box=619,667,723,755 size=700x592 on=G01
2026-12-03 19:24:11 UTC  CROP  X01 X01_c01.jpg scan_box=546,356,746,465 size=700x382 on=G01
2026-12-03 19:24:12 UTC  CROP  X02 X02_c01.jpg scan_box=265,1600,477,1690 size=700x297 on=G03
2026-12-03 19:28:37 UTC  APPLY  places=8 changed=7 page_sha256=a63b27a15018a208c436ed1cea80b3609b072a71477a4168f46975b2a0d0a71b answers_sha256=2a1e96d6ba36e2baf5577529a7e969bd8a462bf662ad46afa9c40d8c459161fe unknown_commands=0
2026-12-03 19:28:37 UTC  DONE  all conditions hold
2026-12-03 19:29:01 UTC  DONE  all conditions hold
```
