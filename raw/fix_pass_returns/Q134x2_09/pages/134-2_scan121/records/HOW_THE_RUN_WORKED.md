# How the run worked: Q134x2_09_134-2_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_09_134-2_121

Page: cote 134-2, scan 121. Written by tools/done.py from out/progress.log, 2026-12-03 08:20:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:10:52 UTC  PLACES  places=1 pictures=5 his=1 placed_by_map=5
2026-12-03 08:11:18 UTC  CROP  P03 P03_c01.jpg scan_box=1068,1267,1167,1318 size=700x361
2026-12-03 08:11:18 UTC  CROP  P06 P06_c01.jpg scan_box=319,2103,935,2299 size=700x223 on=page.jpg
2026-12-03 08:11:18 UTC  CROP  P06 P06_c02.jpg scan_box=922,2111,1550,2299 size=700x210 on=page.jpg
2026-12-03 08:11:42 UTC  READINGS  places=1 letters=1 seen_sha256=13959e3080ff81db2df2deccf93be56b78f1c90eb968b581acda5da97874c580
2026-12-03 08:12:01 UTC  APPLY  places=1 changed=1 page_sha256=9f1009164c860eb90252b0e8b87e930a04355cd984aec4c9aec9b45df25d1b98 answers_sha256=9677921cb60a9250f412318489cdfd4b3374cafb3c445d180529d525a775aa7e unknown_commands=0
2026-12-03 08:12:01 UTC  DONE  all conditions hold
2026-12-03 08:20:12 UTC  DONE  all conditions hold
```
