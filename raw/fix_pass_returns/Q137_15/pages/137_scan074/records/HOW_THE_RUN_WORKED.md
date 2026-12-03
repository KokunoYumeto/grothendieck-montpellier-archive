# How the run worked: Q137_15_137_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_15_137_074

Page: cote 137, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:50 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 15:14:02 UTC  CROP  P01 P01_c01.jpg scan_box=1003,145,1260,255 size=700x300
2026-12-03 15:14:23 UTC  READINGS  places=1 letters=2 seen_sha256=648d38b8632618a9374f7e520998f10f14c5039437fbc3992a385e0dd025f79c
2026-12-03 15:14:58 UTC  CROP  X01 X01_c01.jpg scan_box=543,91,743,157 size=700x231 on=G01
2026-12-03 15:14:58 UTC  CROP  X02 X02_c01.jpg scan_box=1144,151,1400,263 size=700x306 on=page.jpg
2026-12-03 15:16:13 UTC  APPLY  places=1 changed=2 page_sha256=291500936484f1db3115c2bd05ae99fcb67a6a6ea5e6c17e8d454415f056614f answers_sha256=b6479c9ff94491195c21cd4ab7cae7ab9d4197015b193fa9cb5b9d3d1d8e6772 unknown_commands=0
2026-12-03 15:16:13 UTC  DONE  all conditions hold
2026-12-03 15:25:52 UTC  DONE  all conditions hold
```
