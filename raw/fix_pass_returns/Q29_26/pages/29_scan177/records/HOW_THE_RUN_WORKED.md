# How the run worked: Q29_26_29_177

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_26_29_177

Page: cote 29, scan 177. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:22 UTC  PLACES  places=8 pictures=4 his=4 placed_by_map=9
2026-12-03 16:08:01 UTC  CROP  P01 P01_c01.jpg scan_box=587,32,795,140 size=700x363
2026-12-03 16:08:01 UTC  CROP  P01 P01_c02.jpg scan_box=396,411,836,613 size=700x321
2026-12-03 16:08:02 UTC  CROP  P02 P02_c01.jpg scan_box=472,607,708,698 size=700x270
2026-12-03 16:08:02 UTC  CROP  P04 P04_c01.jpg scan_box=1038,672,1553,823 size=700x205
2026-12-03 16:08:02 UTC  CROP  P04 P04_c02.jpg scan_box=1005,870,1352,1007 size=700x276
2026-12-03 16:08:02 UTC  CROP  P05 P05_c01.jpg scan_box=571,1066,842,1174 size=700x279
2026-12-03 16:08:03 UTC  CROP  P06 P06_c01.jpg scan_box=679,1152,998,1240 size=700x193
2026-12-03 16:08:03 UTC  CROP  P07 P07_c01.jpg scan_box=293,1223,605,1308 size=700x191
2026-12-03 16:08:03 UTC  CROP  P08 P08_c01.jpg scan_box=515,1367,771,1461 size=700x257
2026-12-03 16:08:03 UTC  CROP  P08 P08_c02.jpg scan_box=852,1273,1115,1460 size=700x498
2026-12-03 16:08:03 UTC  CROP  P09 P09_c01.jpg scan_box=618,1541,1099,1670 size=700x188
2026-12-03 16:08:04 UTC  CROP  P09 P09_c02.jpg scan_box=681,1640,934,1874 size=700x647 on=page.jpg
2026-12-03 16:09:35 UTC  READINGS  places=8 letters=15 seen_sha256=35328f1d45c27feca2715e770f644dd3465974ceaf5378cd2ef44df80a2f5d4c
2026-12-03 16:11:49 UTC  APPLY  places=8 changed=6 page_sha256=f50745c586e0559a983a84d56a660746db6f114c4e3ad278dfb811ac055435e8 answers_sha256=dd4cf99b90bf97bc3693f5228723c915a32f30888e843fe25c2a6895b2220ea5 unknown_commands=0
2026-12-03 16:11:49 UTC  DONE  all conditions hold
2026-12-03 16:12:41 UTC  DONE  all conditions hold
```
