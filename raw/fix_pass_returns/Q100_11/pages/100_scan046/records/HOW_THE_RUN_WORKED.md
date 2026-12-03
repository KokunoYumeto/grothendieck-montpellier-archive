# How the run worked: Q100_11_100_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_11_100_046

Page: cote 100, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 19:18:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| open | 3 |

| decided by | places |
|---|---|
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:11:25 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=3
2026-12-03 19:12:34 UTC  CROP  P03 P03_c01.jpg scan_box=1429,550,1610,626 size=700x294 on=G01
2026-12-03 19:12:34 UTC  CROP  P04 P04_c01.jpg scan_box=334,1108,449,1179 size=700x432
2026-12-03 19:12:34 UTC  CROP  P04 P04_c02.jpg scan_box=877,1106,1111,1185 size=700x236
2026-12-03 19:12:35 UTC  CROP  P05 P05_c01.jpg scan_box=754,1739,1221,1829 size=700x135
2026-12-03 19:12:35 UTC  CROP  X01 X01_c01.jpg scan_box=942,544,1183,607 size=700x183 on=G01
2026-12-03 19:14:37 UTC  READINGS  places=3 letters=3 seen_sha256=d0a232fa4eedf81880f5d75807544da8477ac2a90420b2d0d7c09c9b8274793d
2026-12-03 19:18:28 UTC  APPLY  places=3 changed=3 page_sha256=99598b8971cf30c0e7b923dc487a529a90abbc49e00b088405070201333a87a1 answers_sha256=7d9818455992a9a3467b660c4ee38b57e519883d0de2902a3086b486705bf38f unknown_commands=0
2026-12-03 19:18:28 UTC  DONE  all conditions hold
2026-12-03 19:18:58 UTC  DONE  all conditions hold
```
