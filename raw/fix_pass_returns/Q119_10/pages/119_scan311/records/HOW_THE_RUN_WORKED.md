# How the run worked: Q119_10_119_311

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_10_119_311

Page: cote 119, scan 311. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:18:19 UTC  PLACES  places=1 pictures=2 his=0 placed_by_map=2
2026-12-03 08:19:08 UTC  CROP  P02 P02_c01.jpg scan_box=1352,1112,1400,1154 size=700x612
2026-12-03 08:19:08 UTC  CROP  P01 P01_c01.jpg scan_box=758,110,919,148 size=700x165
2026-12-03 08:20:03 UTC  READINGS  places=1 letters=1 seen_sha256=2bd1960cef5cedede9de4e5f4b9ad7638d62618caf017fe92b400afeb07fa47b
2026-12-03 08:20:46 UTC  CROP  X02 X02_c01.jpg scan_box=819,311,1083,367 size=700x148 on=page.jpg
2026-12-03 08:24:46 UTC  APPLY  places=1 changed=2 page_sha256=f04837a725cd93a33b9a34e1a33c0d8407161ed7a6023636b8d4a8d3fc3eb97a answers_sha256=ae4c48d2f81aba3b3ed4af4c0fdb7103e0c773ad4c8620805247922cac8eb718 unknown_commands=0
2026-12-03 08:24:46 UTC  DONE  all conditions hold
2026-12-03 08:25:14 UTC  DONE  all conditions hold
```
