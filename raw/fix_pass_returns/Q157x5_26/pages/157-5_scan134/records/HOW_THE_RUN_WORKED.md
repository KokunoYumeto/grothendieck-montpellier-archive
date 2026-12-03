# How the run worked: Q157x5_26_157-5_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_26_157-5_134

Page: cote 157-5, scan 134. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:17 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=18
2026-12-03 15:40:37 UTC  CROP  P01 P01_c01.jpg scan_box=890,372,1282,486 size=700x204
2026-12-03 15:40:37 UTC  CROP  P03 P03_c01.jpg scan_box=132,1086,695,1175 size=700x111
2026-12-03 15:40:37 UTC  CROP  P05 P05_c01.jpg scan_box=893,1090,1030,1212 size=700x623
2026-12-03 15:40:38 UTC  CROP  P10 P10_c01.jpg scan_box=997,1587,1436,1710 size=700x196 on=G04
2026-12-03 15:40:38 UTC  CROP  P11 P11_c01.jpg scan_box=1156,1680,1312,1764 size=700x377 on=G04
2026-12-03 15:40:38 UTC  CROP  P12 P12_c01.jpg scan_box=572,1757,1134,1873 size=700x144 on=G04
2026-12-03 15:40:38 UTC  CROP  P14 P14_c01.jpg scan_box=1399,1765,1616,1858 size=700x300 on=G04
2026-12-03 15:40:39 UTC  CROP  P16 P16_c01.jpg scan_box=282,2163,550,2253 size=700x235
2026-12-03 15:40:39 UTC  CROP  P17 P17_c01.jpg scan_box=382,2279,706,2349 size=700x151
2026-12-03 15:40:39 UTC  CROP  P18 P18_c01.jpg scan_box=855,2261,1206,2346 size=700x170
2026-12-03 15:41:56 UTC  READINGS  places=10 letters=10 seen_sha256=ba607590c0dbc0c111555fdc291cab633e5d47794302fcf34b0d0deefccf26dc
2026-12-03 15:43:51 UTC  CROP  P14 P14_c02.jpg scan_box=1452,1773,1560,1837 size=700x415 on=G04
2026-12-03 15:46:19 UTC  CROP  P12 P12_c02.jpg scan_box=859,1758,1060,1818 size=700x209 on=G04
2026-12-03 15:47:21 UTC  APPLY  places=10 changed=10 page_sha256=3b532445f0ec12f218fe8820d6317398eaa4133660c27c036c389a4c50b7415c answers_sha256=b0e845556db5d6c4ca7b6072956a5560a7597fac88b285f833bd1c7f73321d1a unknown_commands=0
2026-12-03 15:47:21 UTC  DONE  all conditions hold
2026-12-03 15:47:51 UTC  DONE  all conditions hold
```
