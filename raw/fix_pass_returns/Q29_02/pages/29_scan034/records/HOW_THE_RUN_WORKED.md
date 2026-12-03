# How the run worked: Q29_02_29_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_02_29_034

Page: cote 29, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:15:55 UTC  PLACES  places=5 pictures=2 his=1 placed_by_map=14
2026-12-03 15:17:06 UTC  CROP  P03 P03_c01.jpg scan_box=734,258,879,316 size=700x280
2026-12-03 15:17:06 UTC  CROP  P05 P05_c01.jpg scan_box=257,325,338,374 size=700x423
2026-12-03 15:17:06 UTC  CROP  P11 P11_c01.jpg scan_box=374,395,433,448 size=700x629
2026-12-03 15:17:07 UTC  CROP  P13 P13_c01.jpg scan_box=743,626,794,676 size=700x686
2026-12-03 15:17:07 UTC  CROP  P14 P14_c01.jpg scan_box=806,629,1102,701 size=700x170
2026-12-03 15:17:48 UTC  READINGS  places=5 letters=10 seen_sha256=33fb29b73e14b0e930d8bdb4bd733de768287acfa91a0065e67736e09f07cc4c
2026-12-03 15:18:40 UTC  CROP  X01 X01_c01.jpg scan_box=1434,466,1673,547 size=700x237 on=page.jpg
2026-12-03 15:18:40 UTC  CROP  P06 P06_c01.jpg scan_box=1130,323,1298,375 size=700x217 on=G01
2026-12-03 15:19:29 UTC  APPLY  places=5 changed=2 page_sha256=deacf9003921563ff07125e222025c72b5ec3c94d59299c91cca95425e3c531b answers_sha256=9624fc278c2f24c72058cda35d8a13f24ae7118bbb57209d7a13bfef8e5b98fb unknown_commands=0
2026-12-03 15:19:29 UTC  DONE  all conditions hold
```
