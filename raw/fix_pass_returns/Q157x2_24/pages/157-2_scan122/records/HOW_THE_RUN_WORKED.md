# How the run worked: Q157x2_24_157-2_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_24_157-2_122

Page: cote 157-2, scan 122. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:09 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=24
2026-12-03 16:09:52 UTC  CROP  P01 P01_c01.jpg scan_box=1056,91,1404,159 size=700x137 on=G01
2026-12-03 16:09:52 UTC  CROP  P05 P05_c01.jpg scan_box=529,361,844,459 size=700x218 on=G02
2026-12-03 16:09:52 UTC  CROP  P05 P05_c02.jpg scan_box=1029,345,1187,445 size=700x443 on=G02
2026-12-03 16:09:52 UTC  CROP  P06 P06_c01.jpg scan_box=576,722,865,831 size=700x264 on=G03
2026-12-03 16:09:53 UTC  CROP  P08 P08_c01.jpg scan_box=1051,1062,1179,1149 size=700x476 on=G03
2026-12-03 16:09:53 UTC  CROP  P16 P16_c01.jpg scan_box=959,1600,1224,1688 size=700x232 on=G05
2026-12-03 16:09:53 UTC  CROP  P20 P20_c01.jpg scan_box=454,1865,528,1925 size=700x568 on=G06
2026-12-03 16:09:53 UTC  CROP  P22 P22_c01.jpg scan_box=640,1928,1070,2198 size=700x440 on=G06
2026-12-03 16:09:53 UTC  CROP  P22 P22_c02.jpg scan_box=1355,1933,1660,2042 size=700x250 on=G06
2026-12-03 16:11:47 UTC  READINGS  places=7 letters=7 seen_sha256=cf1ac864a2b64dc6f15d20dc50a9ab2d8e0494e73284f45d9e6a525d4fc277a1
2026-12-03 16:14:39 UTC  CROP  P22 P22_c03.jpg scan_box=709,2076,811,2156 size=700x549 on=G06
2026-12-03 16:17:13 UTC  APPLY  places=7 changed=7 page_sha256=bea4ed735bf07c0e4fe90fbf8100f07bb239f1e8aef694d947cf213f5f8b94fc answers_sha256=5f45ae603a754b64ff7e1edff690770778688f2bfbfa47e9859d19fa67142c92 unknown_commands=0
2026-12-03 16:17:13 UTC  DONE  all conditions hold
2026-12-03 16:25:13 UTC  DONE  all conditions hold
```
