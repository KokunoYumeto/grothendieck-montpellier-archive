# How the run worked: Q157x5_54_157-5_270

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_54_157-5_270

Page: cote 157-5, scan 270. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:39 UTC.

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
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:13 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=9
2026-12-03 20:12:25 UTC  CROP  P07 P07_c01.jpg scan_box=1170,895,1618,1139 size=700x381 on=page.jpg
2026-12-03 20:12:25 UTC  CROP  P07 P07_c02.jpg scan_box=1103,1048,1541,1332 size=700x454 on=G02
2026-12-03 20:12:25 UTC  CROP  P08 P08_c01.jpg scan_box=990,1386,1226,1628 size=683x700
2026-12-03 20:12:25 UTC  CROP  P08 P08_c02.jpg scan_box=1203,1486,1549,1789 size=700x613
2026-12-03 20:12:25 UTC  CROP  P09 P09_c01.jpg scan_box=1212,1820,1439,1927 size=700x330
2026-12-03 20:12:32 UTC  CROP  P05 P05_c01.jpg scan_box=1110,707,1618,895 size=700x259 on=page.jpg
2026-12-03 20:12:43 UTC  READINGS  places=3 letters=3 seen_sha256=f38a599587b1e2ddbc70dc0623672171d1340fd87a891f5212077354419cee3e
2026-12-03 20:12:51 UTC  CROP  X01 X01_c01.jpg scan_box=273,1921,614,2053 size=700x271 on=G02
2026-12-03 20:13:27 UTC  APPLY  places=3 changed=3 page_sha256=d185fc29c3ddd54cfc6dff33ffa79ac1062ac2caaa277f1e6dc4b7590f4f39bb answers_sha256=9f55111cd4718dbbaf576bed99ad73bd6856cccb6c4241cdc111fbc4a3cb06bc unknown_commands=0
2026-12-03 20:13:27 UTC  DONE  all conditions hold
2026-12-03 20:18:39 UTC  DONE  all conditions hold
```
