# How the run worked: Q64_18_64_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_18_64_040

Page: cote 64, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| open | 4 |

| decided by | places |
|---|---|
| STROKE | 4 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:12:49 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=6
2026-12-03 17:13:53 UTC  CROP  P01 P01_c01.jpg scan_box=575,60,776,153 size=700x324 on=G02
2026-12-03 17:13:53 UTC  CROP  P02 P02_c01.jpg scan_box=287,396,898,526 size=700x149
2026-12-03 17:13:53 UTC  CROP  P02 P02_c02.jpg scan_box=1581,651,2241,846 size=700x207
2026-12-03 17:13:53 UTC  CROP  P06 P06_c01.jpg scan_box=1698,1296,2147,1427 size=700x204
2026-12-03 17:13:54 UTC  CROP  P08 P08_c01.jpg scan_box=1966,218,2269,832 size=345x700
2026-12-03 17:13:54 UTC  CROP  P08 P08_c02.jpg scan_box=1994,768,2194,1429 size=212x700
2026-12-03 17:15:24 UTC  READINGS  places=4 letters=7 seen_sha256=2ff1757944020e43d304ee513e876f29fdda80e0e52e8195ce3d054c31f7188d
2026-12-03 17:18:23 UTC  APPLY  places=4 changed=4 page_sha256=64418c9b6a4f2eaaa0583f65fcdc3c1982c33bfc1cd24fd5052806f2c84b5c31 answers_sha256=39278558c4a006c3dd2f6d9b53e922fd70e477c08a455854242f545d11319a3a unknown_commands=0
2026-12-03 17:18:23 UTC  DONE  all conditions hold
```
