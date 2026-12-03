# How the run worked: Q157x5_98_157-5_521

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_98_157-5_521

Page: cote 157-5, scan 521. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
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
2026-12-03 15:30:47 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=19
2026-12-03 15:31:42 UTC  CROP  P04 P04_c01.jpg scan_box=398,419,588,525 size=700x391
2026-12-03 15:31:42 UTC  CROP  P05 P05_c01.jpg scan_box=476,520,644,605 size=700x354
2026-12-03 15:31:42 UTC  CROP  P06 P06_c01.jpg scan_box=646,586,772,692 size=700x589
2026-12-03 15:31:43 UTC  CROP  P11 P11_c01.jpg scan_box=382,1001,803,1114 size=700x188 on=G03
2026-12-03 15:31:43 UTC  CROP  P12 P12_c01.jpg scan_box=1247,1041,1466,1116 size=700x240
2026-12-03 15:31:43 UTC  CROP  P13 P13_c01.jpg scan_box=926,1238,1191,1339 size=700x267
2026-12-03 15:31:43 UTC  CROP  P13 P13_c02.jpg scan_box=1140,1231,1400,1331 size=700x269
2026-12-03 15:31:44 UTC  CROP  P16 P16_c01.jpg scan_box=1219,1917,1618,1997 size=700x140
2026-12-03 15:31:44 UTC  CROP  P17 P17_c01.jpg scan_box=1299,2000,1450,2093 size=700x431
2026-12-03 15:31:44 UTC  CROP  P19 P19_c01.jpg scan_box=274,2281,430,2342 size=700x274
2026-12-03 15:33:40 UTC  READINGS  places=9 letters=9 seen_sha256=0fce0f6987ba7a94aee1b87c3cc7fa5b0535dcb7eeb3294415664fe9353cbf5a
2026-12-03 15:35:27 UTC  APPLY  places=9 changed=8 page_sha256=b6e3fb0312c9609ceb251af8734f4ae248488e2e0196a307cd9a42653e40889e answers_sha256=beb2970636a2882c39032f8844f36153cefa4a3bf497944d05123246cd861e4e unknown_commands=0
2026-12-03 15:35:28 UTC  DONE  all conditions hold
```
