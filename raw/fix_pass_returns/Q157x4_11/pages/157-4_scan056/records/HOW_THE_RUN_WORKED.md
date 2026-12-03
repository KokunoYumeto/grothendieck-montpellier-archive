# How the run worked: Q157x4_11_157-4_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_11_157-4_056

Page: cote 157-4, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:57 UTC.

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
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:17:49 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=18
2026-12-03 17:18:20 UTC  CROP  P01 P01_c01.jpg scan_box=656,103,996,186 size=700x171
2026-12-03 17:18:20 UTC  CROP  P03 P03_c01.jpg scan_box=1338,382,1485,449 size=700x319
2026-12-03 17:18:20 UTC  CROP  P04 P04_c01.jpg scan_box=241,622,380,689 size=700x337
2026-12-03 17:18:21 UTC  CROP  P10 P10_c01.jpg scan_box=898,1359,1038,1437 size=700x390
2026-12-03 17:18:21 UTC  CROP  P14 P14_c01.jpg scan_box=1343,1598,1478,1663 size=700x337
2026-12-03 17:18:21 UTC  CROP  X01 X01_c01.jpg scan_box=495,699,574,755 size=700x496 on=G02
2026-12-03 17:18:21 UTC  CROP  P11 P11_c01.jpg scan_box=1137,1399,1429,1515 size=700x278 on=G04
2026-12-03 17:18:59 UTC  READINGS  places=5 letters=5 seen_sha256=ecca1b63aab66609b959110863623d2681733ee1f17f9bdaeaff68ce21807c2b
2026-12-03 17:20:29 UTC  APPLY  places=5 changed=5 page_sha256=5d194a600a8901177ae7ac9b421de0bf7cbaf4747900a30347ea966c6fdfd23f answers_sha256=c316b684e6123e43a52283827b24b93a25eb96def8a7b2dd1e4cb8d9dbef7bc7 unknown_commands=0
2026-12-03 17:20:29 UTC  DONE  all conditions hold
2026-12-03 17:20:57 UTC  DONE  all conditions hold
```
