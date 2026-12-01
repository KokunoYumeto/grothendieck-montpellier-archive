# How the run worked: N34_10_34_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_10_34_128

Page: cote 34, scan 128. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:00 UTC.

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
| a letter | 6 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:08 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 17:51:58 UTC  CROP  P01 P01_c01.jpg scan_box=386,65,553,140 size=700x314
2026-12-01 17:51:59 UTC  CROP  P01 P01_c02.jpg scan_box=545,52,713,132 size=700x333
2026-12-01 17:51:59 UTC  CROP  P01 P01_c03.jpg scan_box=739,18,1146,96 size=700x134
2026-12-01 17:52:00 UTC  CROP  P21 P21_c01.jpg scan_box=619,1628,715,1735 size=628x700
2026-12-01 17:52:00 UTC  CROP  P24 P24_c01.jpg scan_box=321,1749,396,1816 size=700x625
2026-12-01 17:52:00 UTC  CROP  P25 P25_c01.jpg scan_box=446,1710,619,1797 size=700x352
2026-12-01 17:52:01 UTC  CROP  P27 P27_c01.jpg scan_box=984,1714,1104,1798 size=700x490
2026-12-01 17:52:01 UTC  CROP  P30 P30_c01.jpg scan_box=565,1891,648,1967 size=700x641
2026-12-01 17:52:02 UTC  CROP  P30 P30_c02.jpg scan_box=648,1896,834,1969 size=700x275
2026-12-01 17:52:02 UTC  CROP  P34 P34_c01.jpg scan_box=255,2026,768,2137 size=700x151 on=page.jpg
2026-12-01 17:52:39 UTC  READINGS  places=8 letters=16 seen_sha256=8eac355af6a8ce497c8c0b0a2693586cff20fcd6985c2a8054f75a27ee7c5d68
2026-12-01 17:53:38 UTC  CROP  P21 P21_c02.jpg scan_box=640,1643,682,1700 size=516x700
2026-12-01 17:54:17 UTC  APPLY  places=8 changed=2 page_sha256=83f3b992916c83cceb5438524886a0feb455cfe1bef1eef847356c2ba03dcf09 answers_sha256=5e1eab37235190046ac739590f062be7cfa58ebd8e67d11c3c4ef00a4696ca7f unknown_commands=0
2026-12-01 17:54:17 UTC  DONE  all conditions hold
2026-12-01 18:06:00 UTC  DONE  all conditions hold
```
