# How the run worked: Q157x4_54_157-4_273

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_54_157-4_273

Page: cote 157-4, scan 273. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:17 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=30
2026-12-03 15:35:07 UTC  CROP  P01 P01_c01.jpg scan_box=727,7,808,86 size=700x683
2026-12-03 15:35:07 UTC  CROP  P03 P03_c01.jpg scan_box=1183,152,1270,228 size=700x611
2026-12-03 15:35:07 UTC  CROP  P04 P04_c01.jpg scan_box=567,288,1143,416 size=700x156
2026-12-03 15:35:07 UTC  CROP  P06 P06_c01.jpg scan_box=549,505,706,586 size=700x361
2026-12-03 15:35:08 UTC  CROP  P07 P07_c01.jpg scan_box=705,501,805,586 size=700x595
2026-12-03 15:35:08 UTC  CROP  P10 P10_c01.jpg scan_box=622,642,1001,734 size=700x170
2026-12-03 15:35:08 UTC  CROP  P11 P11_c01.jpg scan_box=1156,609,1346,677 size=700x251
2026-12-03 15:35:08 UTC  CROP  P13 P13_c01.jpg scan_box=930,656,1308,746 size=700x167
2026-12-03 15:35:09 UTC  CROP  P15 P15_c01.jpg scan_box=1411,662,1656,747 size=700x243
2026-12-03 15:35:09 UTC  CROP  P16 P16_c01.jpg scan_box=442,858,581,936 size=700x393
2026-12-03 15:35:09 UTC  CROP  P31 P31_c01.jpg scan_box=14,723,447,1126 size=700x652
2026-12-03 15:35:09 UTC  CROP  X01 X01_c01.jpg scan_box=841,1156,1042,1266 size=700x383 on=G02
2026-12-03 15:35:10 UTC  CROP  X02 X02_c01.jpg scan_box=1337,1690,1548,1797 size=700x355 on=G03
2026-12-03 15:36:27 UTC  READINGS  places=11 letters=11 seen_sha256=d40ad28876e280951bda7c020285f388b99b992fa4fc9e55a079e9deb335739a
2026-12-03 15:38:20 UTC  CROP  X03 X03_c01.jpg scan_box=1088,1299,1271,1392 size=700x356 on=G03
2026-12-03 15:39:57 UTC  APPLY  places=11 changed=14 page_sha256=25d484e8047793839e0e210e2e7a4a23e6f84a387148be0adf4da5a58d76bd31 answers_sha256=988276560d23ff0323f2844923f7a04291130123567dfef48434d287e1088df6 unknown_commands=0
2026-12-03 15:39:57 UTC  DONE  all conditions hold
2026-12-03 15:41:01 UTC  DONE  all conditions hold
```
