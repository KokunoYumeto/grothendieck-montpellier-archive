# How the run worked: N34_15_34_171

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_15_34_171

Page: cote 34, scan 171. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:19 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=2
2026-12-01 17:52:04 UTC  CROP  P01 P01_c01.jpg scan_box=136,170,217,266 size=591x700 on=page.jpg
2026-12-01 17:52:04 UTC  CROP  P01 P01_c02.jpg scan_box=243,178,384,266 size=700x437 on=page.jpg
2026-12-01 17:52:05 UTC  CROP  P01 P01_c03.jpg scan_box=524,24,761,144 size=700x354
2026-12-01 17:52:05 UTC  CROP  P02 P02_c01.jpg scan_box=289,387,462,477 size=700x364
2026-12-01 17:52:05 UTC  CROP  P02 P02_c02.jpg scan_box=301,476,451,579 size=700x481
2026-12-01 17:52:06 UTC  CROP  P05 P05_c01.jpg scan_box=228,751,570,892 size=700x289 on=page.jpg
2026-12-01 17:52:24 UTC  READINGS  places=3 letters=6 seen_sha256=0724447379adc9d784f2146cc91b0f0dc8a4771807036bbd4cd90fb2fb2bdad1
2026-12-01 17:52:43 UTC  CROP  P01 P01_c04.jpg scan_box=615,178,952,246 size=700x141
2026-12-01 17:53:24 UTC  APPLY  places=3 changed=1 page_sha256=51e927003d02c582aef05b91c72095f8d8e4f1db6c538e77ab109085d9e1e74b answers_sha256=1b8a883e3fda29b38e6b6ad2033f65eefaabdde4f842460dda2ff8e9b819b2f4 unknown_commands=0
2026-12-01 17:53:24 UTC  DONE  all conditions hold
2026-12-01 18:09:40 UTC  DONE  all conditions hold
```
