# How the run worked: Q157x1_04_157-1_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_04_157-1_020

Page: cote 157-1, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 18:33:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:48 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=18
2026-12-03 18:26:37 UTC  CROP  P03 P03_c01.jpg scan_box=831,429,951,497 size=700x397
2026-12-03 18:26:37 UTC  CROP  P05 P05_c01.jpg scan_box=258,504,572,608 size=700x232
2026-12-03 18:26:37 UTC  CROP  P10 P10_c01.jpg scan_box=942,1442,1044,1520 size=700x535
2026-12-03 18:26:38 UTC  CROP  P11 P11_c01.jpg scan_box=862,1559,1031,1646 size=700x360 on=G03
2026-12-03 18:26:38 UTC  CROP  P14 P14_c01.jpg scan_box=432,1919,552,2019 size=700x583
2026-12-03 18:26:38 UTC  CROP  P14 P14_c02.jpg scan_box=1219,1879,1352,2006 size=700x668
2026-12-03 18:26:38 UTC  CROP  P14 P14_c03.jpg scan_box=1428,1859,1665,1967 size=700x319
2026-12-03 18:26:38 UTC  CROP  P17 P17_c01.jpg scan_box=1270,1990,1380,2065 size=700x477
2026-12-03 18:27:26 UTC  READINGS  places=5 letters=5 seen_sha256=c9c1169fef377e0d2e97fa1105db5357bd7b107be13f3929059324d18f03205f
2026-12-03 18:28:41 UTC  CROP  P18 P18_c01.jpg scan_box=643,2099,803,2205 size=700x464 on=G03
2026-12-03 18:29:39 UTC  APPLY  places=5 changed=2 page_sha256=86332c4d8c126d75ab42fbf1c2d3437bc3a9720a4f57deb8b9eef19210757dec answers_sha256=44af4590782ec2869a375e6dbe388db35d119442c58019616017ed2c3362ddf7 unknown_commands=0
2026-12-03 18:29:39 UTC  DONE  all conditions hold
2026-12-03 18:33:47 UTC  DONE  all conditions hold
```
