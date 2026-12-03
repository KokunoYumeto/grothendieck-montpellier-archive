# How the run worked: Q157x2_49_157-2_246

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_49_157-2_246

Page: cote 157-2, scan 246. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:37 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=28
2026-12-03 15:33:48 UTC  CROP  P01 P01_c01.jpg scan_box=545,225,806,316 size=700x244
2026-12-03 15:33:48 UTC  CROP  P01 P01_c02.jpg scan_box=895,224,1153,309 size=700x231
2026-12-03 15:33:49 UTC  CROP  P07 P07_c01.jpg scan_box=1110,624,1261,698 size=700x343
2026-12-03 15:33:49 UTC  CROP  P08 P08_c01.jpg scan_box=690,709,1093,822 size=700x196
2026-12-03 15:33:49 UTC  CROP  P09 P09_c01.jpg scan_box=426,855,529,933 size=700x530
2026-12-03 15:33:49 UTC  CROP  P12 P12_c01.jpg scan_box=507,1411,747,1508 size=700x283
2026-12-03 15:33:50 UTC  CROP  P13 P13_c01.jpg scan_box=830,1399,1035,1472 size=700x249
2026-12-03 15:33:50 UTC  CROP  P15 P15_c01.jpg scan_box=804,1483,875,1556 size=681x700
2026-12-03 15:33:50 UTC  CROP  P16 P16_c01.jpg scan_box=763,1619,892,1680 size=700x331 on=G03
2026-12-03 15:33:50 UTC  CROP  P19 P19_c01.jpg scan_box=1128,1728,1352,1796 size=700x212
2026-12-03 15:33:51 UTC  CROP  P21 P21_c01.jpg scan_box=1005,1771,1163,1879 size=700x478
2026-12-03 15:33:51 UTC  CROP  P23 P23_c01.jpg scan_box=1273,1754,1564,1851 size=700x233
2026-12-03 15:33:51 UTC  CROP  P25 P25_c01.jpg scan_box=723,1957,1102,2070 size=700x209 on=G03
2026-12-03 15:33:51 UTC  CROP  P25 P25_c02.jpg scan_box=1100,1932,1285,2024 size=700x348 on=G03
2026-12-03 15:35:27 UTC  READINGS  places=12 letters=12 seen_sha256=f88678120dc3d7d73d95e193529bf40fe3d9b65d440e6c824b04b090b89b6b90
2026-12-03 15:36:42 UTC  CROP  P01 P01_c03.jpg scan_box=902,86,1222,174 size=700x192
2026-12-03 15:38:15 UTC  APPLY  places=12 changed=9 page_sha256=a8aa2ac0f5406565fd09485356557185dfb97613e2952315ab38abe593fa4986 answers_sha256=4fe098b36402105048dc5e427cb902ccb6855aa637eebed920b1cec1ea6961c4 unknown_commands=0
2026-12-03 15:38:16 UTC  DONE  all conditions hold
2026-12-03 15:47:10 UTC  DONE  all conditions hold
```
