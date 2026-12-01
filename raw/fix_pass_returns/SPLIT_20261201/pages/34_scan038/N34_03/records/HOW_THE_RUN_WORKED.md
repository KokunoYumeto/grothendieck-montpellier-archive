# How the run worked: N34_03_34_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_03_34_038

Page: cote 34, scan 38. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:59:09 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=12
2026-12-01 17:59:41 UTC  CROP  P04 P04_c01.jpg scan_box=1230,136,1495,193 size=700x151
2026-12-01 17:59:42 UTC  CROP  P06 P06_c01.jpg scan_box=583,242,661,309 size=700x601
2026-12-01 17:59:42 UTC  CROP  P11 P11_c01.jpg scan_box=1289,308,1439,398 size=700x420
2026-12-01 17:59:42 UTC  CROP  P20 P20_c01.jpg scan_box=1496,745,1597,821 size=700x527
2026-12-01 17:59:42 UTC  CROP  P25 P25_c01.jpg scan_box=1311,912,1484,987 size=700x303
2026-12-01 17:59:43 UTC  CROP  P09 P09_c01.jpg scan_box=277,330,348,399 size=700x680
2026-12-01 17:59:43 UTC  CROP  P24 P24_c01.jpg scan_box=473,926,699,987 size=700x189
2026-12-01 17:59:57 UTC  READINGS  places=5 letters=9 seen_sha256=90f260dbbd08ec49c7ee18970d4e4b7c62538b1a7e852a5c98cc6bffedb78b5f
2026-12-01 18:00:37 UTC  APPLY  places=5 changed=2 page_sha256=d79a59a08a0c39930b4a3d7714f3520dd91dedf2f3eb037e7aee217cedb45e2e answers_sha256=e7ce915ab7e4e36e123549f76b11149633a99c4500d8dbffdb2b07488cd40888 unknown_commands=0
2026-12-01 18:00:37 UTC  DONE  all conditions hold
2026-12-01 18:14:32 UTC  DONE  all conditions hold
2026-12-01 18:25:39 UTC  DONE  all conditions hold
```
