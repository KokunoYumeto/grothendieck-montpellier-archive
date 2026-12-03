# How the run worked: Q157x3_58_157-3_290

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_58_157-3_290

Page: cote 157-3, scan 290. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:11:46 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=11
2026-12-03 20:12:07 UTC  CROP  P02 P02_c01.jpg scan_box=720,382,1092,495 size=700x213
2026-12-03 20:12:07 UTC  CROP  P03 P03_c01.jpg scan_box=257,611,480,694 size=700x261
2026-12-03 20:12:07 UTC  CROP  P04 P04_c01.jpg scan_box=1360,837,1541,929 size=700x356
2026-12-03 20:12:07 UTC  CROP  P05 P05_c01.jpg scan_box=534,979,831,1049 size=700x165
2026-12-03 20:12:07 UTC  CROP  P07 P07_c01.jpg scan_box=1080,1086,1332,1221 size=700x375
2026-12-03 20:12:08 UTC  CROP  P12 P12_c01.jpg scan_box=7,662,467,1476 size=396x700
2026-12-03 20:12:08 UTC  CROP  P13 P13_c01.jpg scan_box=15,1069,642,1716 size=678x700
2026-12-03 20:12:08 UTC  CROP  P13 P13_c02.jpg scan_box=7,1552,495,2238 size=498x700
2026-12-03 20:12:08 UTC  CROP  P14 P14_c01.jpg scan_box=1276,1009,1679,1632 size=453x700
2026-12-03 20:12:08 UTC  CROP  P14 P14_c02.jpg scan_box=1220,1404,1679,1971 size=567x700
2026-12-03 20:12:55 UTC  READINGS  places=8 letters=8 seen_sha256=b7592be615a18a5af65b4dd15bc6deb8765f70c9d2120e0643d58a4443469946
2026-12-03 20:13:03 UTC  CROP  X01 X01_c01.jpg scan_box=1187,1654,1464,1767 size=700x286 on=G05
2026-12-03 20:13:40 UTC  APPLY  places=8 changed=9 page_sha256=c60b17551f4d077cd41339533ac9f4873aba06ebb7196be6b07ff5aac81ad05d answers_sha256=fd119b064c01d9e4368f479bfc057de2361034fc78177ea653a1ed590b4c4f56 unknown_commands=0
2026-12-03 20:13:40 UTC  DONE  all conditions hold
2026-12-03 20:15:22 UTC  DONE  all conditions hold
```
