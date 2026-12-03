# How the run worked: Q25_09_25_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_09_25_037

Page: cote 25, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| SENSE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:20 UTC  PLACES  places=2 pictures=7 his=0 placed_by_map=46
2026-12-03 20:14:28 UTC  CROP  P03 P03_c01.jpg scan_box=793,92,965,158 size=700x269
2026-12-03 20:14:29 UTC  CROP  P46 P46_c01.jpg scan_box=1388,2038,1664,2126 size=700x223
2026-12-03 20:14:29 UTC  CROP  P40 P40_c01.jpg scan_box=1209,1806,1500,1885 size=700x190
2026-12-03 20:14:29 UTC  CROP  P33 P33_c01.jpg scan_box=952,1661,1222,1750 size=700x231
2026-12-03 20:14:34 UTC  READINGS  places=2 letters=2 seen_sha256=c875a97de3e5ef3e19773c9d686396907dc01f96c15239791335326f593c88be
2026-12-03 20:14:40 UTC  CROP  X01 X01_c01.jpg scan_box=541,1489,874,1575 size=700x181 on=G06
2026-12-03 20:14:40 UTC  CROP  X02 X02_c01.jpg scan_box=1191,797,1471,865 size=700x170 on=G04
2026-12-03 20:15:04 UTC  APPLY  places=2 changed=3 page_sha256=2fc2adee9bf1f11019cece442834915555bffe866bdf6726a01e026455903978 answers_sha256=301d6a1a137436a84cf4c7b7c0d393fa8678201671a794b59665b947aeb48d78 unknown_commands=0
2026-12-03 20:15:04 UTC  DONE  all conditions hold
2026-12-03 20:18:43 UTC  DONE  all conditions hold
```
