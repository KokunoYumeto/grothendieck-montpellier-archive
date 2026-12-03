# How the run worked: Q157x5_30_157-5_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_30_157-5_153

Page: cote 157-5, scan 153. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:44 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=12
2026-12-03 15:49:34 UTC  CROP  P01 P01_c01.jpg scan_box=1051,82,1134,157 size=700x633
2026-12-03 15:49:34 UTC  CROP  P04 P04_c01.jpg scan_box=839,466,1064,582 size=700x361
2026-12-03 15:49:35 UTC  CROP  P05 P05_c01.jpg scan_box=872,531,1317,626 size=700x149
2026-12-03 15:49:35 UTC  CROP  P07 P07_c01.jpg scan_box=825,1075,986,1179 size=700x452
2026-12-03 15:49:35 UTC  CROP  P08 P08_c01.jpg scan_box=1378,1034,1565,1159 size=700x468
2026-12-03 15:49:36 UTC  CROP  P08 P08_c02.jpg scan_box=1534,1020,1666,1145 size=700x663
2026-12-03 15:49:36 UTC  CROP  P10 P10_c01.jpg scan_box=1467,1666,1614,1781 size=700x548
2026-12-03 15:49:37 UTC  CROP  P11 P11_c01.jpg scan_box=789,1780,1058,1878 size=700x255
2026-12-03 15:49:37 UTC  CROP  P12 P12_c01.jpg scan_box=1075,2023,1427,2106 size=700x165
2026-12-03 15:50:46 UTC  CROP  P05 P05_c02.jpg scan_box=884,563,982,615 size=700x371
2026-12-03 15:51:08 UTC  READINGS  places=8 letters=8 seen_sha256=533ce123b5fe097577997ac58a9961783eea44455f4cfe76fb7957e81e38fe26
2026-12-03 15:52:25 UTC  CROP  P11 P11_c02.jpg scan_box=944,1785,1177,1864 size=700x237
2026-12-03 15:53:30 UTC  APPLY  places=8 changed=7 page_sha256=053e2f4eafe6a7f6b00bdecaab2a1dafb4980169ed6acbd9d2856868ea20c37d answers_sha256=4c86ee1d7590d66f6612f1f272462c38130123d6b401e8d39a02270eb2fdd40c unknown_commands=0
2026-12-03 15:53:30 UTC  DONE  all conditions hold
2026-12-03 16:03:21 UTC  APPLY  places=8 changed=7 page_sha256=053e2f4eafe6a7f6b00bdecaab2a1dafb4980169ed6acbd9d2856868ea20c37d answers_sha256=f2abcd6951e87a62c1f7d935db291401b31b32abad89a472d379a6b97dd55759 unknown_commands=0
2026-12-03 16:03:21 UTC  DONE  all conditions hold
```
