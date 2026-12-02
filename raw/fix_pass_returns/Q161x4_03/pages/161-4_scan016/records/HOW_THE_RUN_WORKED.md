# How the run worked: Q161x4_03_161-4_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_03_161-4_016

Page: cote 161-4, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:06 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=6
2026-12-02 09:21:56 UTC  CROP  P01 P01_c01.jpg scan_box=1240,208,1690,336 size=700x199
2026-12-02 09:21:56 UTC  CROP  P01 P01_c02.jpg scan_box=541,204,1027,332 size=700x184
2026-12-02 09:21:57 UTC  CROP  P03 P03_c01.jpg scan_box=1262,318,1678,597 size=700x469
2026-12-02 09:21:57 UTC  CROP  P04 P04_c01.jpg scan_box=389,390,657,490 size=700x261
2026-12-02 09:21:57 UTC  CROP  P04 P04_c02.jpg scan_box=666,389,1084,483 size=700x157
2026-12-02 09:21:57 UTC  CROP  P05 P05_c01.jpg scan_box=363,568,607,683 size=700x330
2026-12-02 09:21:57 UTC  CROP  P05 P05_c02.jpg scan_box=598,553,994,672 size=700x210
2026-12-02 09:21:57 UTC  CROP  P06 P06_c01.jpg scan_box=967,746,1259,816 size=700x168
2026-12-02 09:21:57 UTC  CROP  P06 P06_c02.jpg scan_box=1262,741,1469,818 size=700x260 on=G02
2026-12-02 09:22:49 UTC  READINGS  places=5 letters=10 seen_sha256=1ecaa0aca340c205d694f54e9878a84b126e7e7ac1adbea8f32d3bc7c6651670
2026-12-02 09:24:26 UTC  APPLY  places=5 changed=4 page_sha256=2b87553662a697423ca10aac64a731ee8e475a0681c4175e2f470613c006e84f answers_sha256=027f94e2c1f0e73ec656ea41784639d7c01d3529f0c8e978a1a25a5e7dd2809a unknown_commands=0
2026-12-02 09:24:27 UTC  DONE  all conditions hold
2026-12-02 09:44:13 UTC  DONE  all conditions hold
```
