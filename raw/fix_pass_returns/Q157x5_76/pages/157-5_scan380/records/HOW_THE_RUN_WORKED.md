# How the run worked: Q157x5_76_157-5_380

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_76_157-5_380

Page: cote 157-5, scan 380. Written by tools/done.py from out/progress.log, 2026-12-03 18:58:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:54:23 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=14
2026-12-03 18:55:07 UTC  CROP  P04 P04_c01.jpg scan_box=245,749,1144,902 size=700x119
2026-12-03 18:55:07 UTC  CROP  P05 P05_c01.jpg scan_box=336,876,615,960 size=700x211
2026-12-03 18:55:07 UTC  CROP  P07 P07_c01.jpg scan_box=1258,771,1513,874 size=700x283
2026-12-03 18:55:07 UTC  CROP  P09 P09_c01.jpg scan_box=1457,1023,1586,1104 size=700x440
2026-12-03 18:55:07 UTC  CROP  P11 P11_c01.jpg scan_box=663,1310,795,1395 size=700x451
2026-12-03 18:55:07 UTC  CROP  P12 P12_c01.jpg scan_box=991,1500,1295,1611 size=700x256
2026-12-03 18:55:08 UTC  CROP  P14 P14_c01.jpg scan_box=843,1938,1161,2049 size=700x244
2026-12-03 18:56:02 UTC  READINGS  places=7 letters=7 seen_sha256=09a6343938c7491ccc7981d52883461711656046be7b4bc70a22129bb9c64c34
2026-12-03 18:56:44 UTC  CROP  P11 P11_c02.jpg scan_box=721,1223,818,1301 size=700x563 on=G02
2026-12-03 18:56:44 UTC  CROP  X01 X01_c01.jpg scan_box=597,1612,1018,1903 size=700x484 on=G03
2026-12-03 18:58:38 UTC  APPLY  places=7 changed=7 page_sha256=aba5feaf6fee39c552d1bb2ab389647a71ef9436dbe4454793eb637acd1b1ec2 answers_sha256=7b760fa3d7db35fcfdd06eb07187279eb606e156ee622cac7af29ad46f56f7a6 unknown_commands=0
2026-12-03 18:58:38 UTC  DONE  all conditions hold
```
