# How the run worked: R83_01_83_037

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R83_01_83_037

Page: cote 83, scan 37. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:59:59 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-01 18:00:18 UTC  CROP  P02 P02_c01.jpg scan_box=1246,79,1343,143 size=700x462
2026-12-01 18:00:18 UTC  CROP  P08 P08_c01.jpg scan_box=423,435,707,562 size=700x313
2026-12-01 18:00:18 UTC  CROP  P08 P08_c02.jpg scan_box=291,631,921,739 size=700x120
2026-12-01 18:00:19 UTC  CROP  P08 P08_c03.jpg scan_box=672,502,929,594 size=700x251
2026-12-01 18:00:29 UTC  READINGS  places=2 letters=4 seen_sha256=11aefb8f3cddfe82550647d40239102142f6d18b28ef1aa51124c0bb8ed7b574
2026-12-01 18:01:10 UTC  APPLY  places=2 changed=1 page_sha256=f58b1838e0a8515f75ed00369240388f1b4aae6c153e5721f78c30df3b7828d8 answers_sha256=b8a54ecc06f1c95b2c964fc38a5089288cb2adfa5acb2a724e882fef0a44fc67 unknown_commands=0
2026-12-01 18:01:10 UTC  DONE  all conditions hold
2026-12-01 18:03:03 UTC  APPLY  places=2 changed=1 page_sha256=d0de9d809dad3620ec89c77aab1462ca9cfa6fddd7f940edba7ce7920b078a6d answers_sha256=b8a54ecc06f1c95b2c964fc38a5089288cb2adfa5acb2a724e882fef0a44fc67 unknown_commands=0
2026-12-01 18:03:03 UTC  DONE  all conditions hold
2026-12-01 18:04:05 UTC  DONE  all conditions hold
2026-12-01 18:05:13 UTC  DONE  all conditions hold
```
