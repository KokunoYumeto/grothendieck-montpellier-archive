# How the run worked: Q157x5_32_157-5_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_32_157-5_160

Page: cote 157-5, scan 160. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:27 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=22
2026-12-03 15:26:15 UTC  CROP  P06 P06_c01.jpg scan_box=675,564,824,629 size=700x305
2026-12-03 15:26:16 UTC  CROP  P12 P12_c01.jpg scan_box=385,899,945,1003 size=700x130
2026-12-03 15:26:17 UTC  CROP  P16 P16_c01.jpg scan_box=1008,1254,1678,1399 size=700x151
2026-12-03 15:26:18 UTC  CROP  P21 P21_c01.jpg scan_box=453,1860,1443,1996 size=700x96
2026-12-03 15:26:19 UTC  CROP  P22 P22_c01.jpg scan_box=377,1927,797,2027 size=700x167
2026-12-03 15:26:19 UTC  CROP  P23 P23_c01.jpg scan_box=20,64,292,563 size=382x700 on=G01
2026-12-03 15:26:20 UTC  CROP  P24 P24_c01.jpg scan_box=8,651,246,1303 size=256x700 on=G01
2026-12-03 15:28:43 UTC  READINGS  places=7 letters=7 seen_sha256=34b1d427ef8c95ddbf4f4d3747591c68f181814569c281a0ae889f58a7e881ca
2026-12-03 15:29:27 UTC  CROP  P22 P22_c02.jpg scan_box=1208,1859,1645,1982 size=700x197 on=G03
2026-12-03 15:29:28 UTC  CROP  P23 P23_c02.jpg scan_box=30,37,251,334 size=521x700 on=G01
2026-12-03 15:30:56 UTC  CROP  X01 X01_c01.jpg scan_box=417,125,597,249 size=700x482 on=G01
2026-12-03 15:32:55 UTC  APPLY  places=7 changed=7 page_sha256=e5ed5dd93929798c9f39a104dd30112e06302899807eb0b6d315afe9da3d1fed answers_sha256=62eb195f6865ee96d44591eb06bc3af00ab978dc313e62b11c4fb63d39692571 unknown_commands=0
2026-12-03 15:32:56 UTC  DONE  all conditions hold
```
