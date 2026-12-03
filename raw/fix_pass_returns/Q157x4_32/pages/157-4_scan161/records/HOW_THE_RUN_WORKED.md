# How the run worked: Q157x4_32_157-4_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_32_157-4_161

Page: cote 157-4, scan 161. Written by tools/done.py from out/progress.log, 2026-12-03 19:01:18 UTC.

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
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:54:43 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=22
2026-12-03 18:56:09 UTC  CROP  P02 P02_c01.jpg scan_box=1308,148,1391,218 size=700x590
2026-12-03 18:56:09 UTC  CROP  P05 P05_c01.jpg scan_box=684,532,774,627 size=663x700
2026-12-03 18:56:10 UTC  CROP  P12 P12_c01.jpg scan_box=978,1108,1340,1216 size=700x209
2026-12-03 18:56:10 UTC  CROP  P13 P13_c01.jpg scan_box=895,1287,1016,1386 size=700x573
2026-12-03 18:56:10 UTC  CROP  P14 P14_c01.jpg scan_box=1093,1269,1216,1348 size=700x450
2026-12-03 18:56:10 UTC  CROP  P18 P18_c01.jpg scan_box=510,1909,847,2017 size=700x224 on=G04
2026-12-03 18:56:10 UTC  CROP  P21 P21_c01.jpg scan_box=466,2037,687,2102 size=700x206 on=G04
2026-12-03 18:56:10 UTC  CROP  P23 P23_c01.jpg scan_box=15,1637,491,2088 size=700x663 on=page.jpg
2026-12-03 18:56:11 UTC  CROP  P23 P23_c02.jpg scan_box=15,2024,527,2348 size=700x443 on=page.jpg
2026-12-03 18:58:15 UTC  CROP  P23 P23_c03.jpg scan_box=203,1820,467,2084 size=700x700 on=page.jpg
2026-12-03 18:58:43 UTC  READINGS  places=8 letters=8 seen_sha256=6beb39fbabcc2223da8c86c5469d46abe28f9355f70a3ace9e0f42ad3493f26f
2026-12-03 19:00:19 UTC  CROP  X01 X01_c01.jpg scan_box=659,965,749,1030 size=700x506 on=G02
2026-12-03 19:01:18 UTC  APPLY  places=8 changed=7 page_sha256=7b5438c8f2b93883d090634b4e1fb23dc20caf37c0defd48a674207b6fe8eccc answers_sha256=ae4d1a322f979334da37098bb37aa55a40d4386a5eab66b8a892e18275f6f3a5 unknown_commands=0
2026-12-03 19:01:18 UTC  DONE  all conditions hold
```
