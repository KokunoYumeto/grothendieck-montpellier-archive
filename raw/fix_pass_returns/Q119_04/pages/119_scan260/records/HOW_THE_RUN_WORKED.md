# How the run worked: Q119_04_119_260

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_04_119_260

Page: cote 119, scan 260. Written by tools/done.py from out/progress.log, 2026-12-03 08:18:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 0 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 4 |

| decided by | places |
|---|---|
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:07:37 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-03 08:08:54 UTC  READINGS  places=4 letters=8 seen_sha256=d8ff4afeccc5428460a70bcabfc9e20b391d46be7b3428cb80f0c81922e6539a
2026-12-03 08:09:31 UTC  CROP  X01 X01_c01.jpg scan_box=1302,689,1569,754 size=700x170 on=page.jpg
2026-12-03 08:09:31 UTC  CROP  X02 X02_c01.jpg scan_box=1511,64,1576,126 size=700x668 on=page.jpg
2026-12-03 08:10:27 UTC  APPLY  places=4 changed=0 page_sha256=6f00d18a403043606ca540a40d82a52f90ccebd98ba3e8fdb4610a36ff0b094f answers_sha256=a4819508191b735e3eff58c43b4573748a86d269029df4d783d614b2f2d9efb8 unknown_commands=0
2026-12-03 08:10:27 UTC  DONE  all conditions hold
2026-12-03 08:18:40 UTC  DONE  all conditions hold
```
