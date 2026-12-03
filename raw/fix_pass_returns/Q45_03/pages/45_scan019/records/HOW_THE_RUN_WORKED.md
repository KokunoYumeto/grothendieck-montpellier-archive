# How the run worked: Q45_03_45_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_03_45_019

Page: cote 45, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:28 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=5
2026-12-03 15:19:50 UTC  CROP  P01 P01_c01.jpg scan_box=436,307,796,410 size=700x200
2026-12-03 15:19:51 UTC  CROP  P01 P01_c02.jpg scan_box=1247,30,1634,133 size=700x186
2026-12-03 15:19:51 UTC  CROP  P02 P02_c01.jpg scan_box=683,478,1014,573 size=700x201
2026-12-03 15:19:51 UTC  CROP  P03 P03_c01.jpg scan_box=986,842,1130,910 size=700x331 on=G03
2026-12-03 15:19:51 UTC  CROP  P04 P04_c01.jpg scan_box=343,1034,545,1147 size=700x392
2026-12-03 15:19:51 UTC  CROP  P05 P05_c01.jpg scan_box=871,1530,1142,1638 size=700x279
2026-12-03 15:19:52 UTC  CROP  P05 P05_c02.jpg scan_box=1236,1619,1382,1712 size=700x446
2026-12-03 15:19:52 UTC  CROP  P06 P06_c01.jpg scan_box=136,1020,265,1168 size=610x700 on=page.jpg
2026-12-03 15:21:30 UTC  READINGS  places=6 letters=12 seen_sha256=45e9fe255db0805dd1e7463e01768bf3c232751f7a9a675aeaafc773add26f9c
2026-12-03 15:26:39 UTC  APPLY  places=6 changed=5 page_sha256=053779776943e2350a08699d17e9a1f75bc76805ea6a8625b849f88c0e189636 answers_sha256=ec7e71b330fe0e22ff58b7c0122de65172b6277baf962c3c4faac00e910996e7 unknown_commands=0
2026-12-03 15:26:39 UTC  DONE  all conditions hold
2026-12-03 15:28:31 UTC  APPLY  places=6 changed=5 page_sha256=053779776943e2350a08699d17e9a1f75bc76805ea6a8625b849f88c0e189636 answers_sha256=ec7e71b330fe0e22ff58b7c0122de65172b6277baf962c3c4faac00e910996e7 unknown_commands=0
2026-12-03 15:28:31 UTC  DONE  all conditions hold
```
