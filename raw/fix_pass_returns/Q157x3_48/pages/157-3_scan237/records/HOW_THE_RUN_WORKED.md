# How the run worked: Q157x3_48_157-3_237

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_48_157-3_237

Page: cote 157-3, scan 237. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:07:49 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=16
2026-12-03 20:08:06 UTC  CROP  P01 P01_c01.jpg scan_box=448,135,741,243 size=700x258
2026-12-03 20:08:07 UTC  CROP  P01 P01_c02.jpg scan_box=815,125,999,258 size=700x506
2026-12-03 20:08:07 UTC  CROP  P02 P02_c01.jpg scan_box=490,255,647,360 size=700x468
2026-12-03 20:08:07 UTC  CROP  P03 P03_c01.jpg scan_box=789,236,1029,349 size=700x330
2026-12-03 20:08:08 UTC  CROP  P04 P04_c01.jpg scan_box=1114,231,1353,320 size=700x261
2026-12-03 20:08:08 UTC  CROP  P08 P08_c01.jpg scan_box=759,563,1000,661 size=700x285
2026-12-03 20:08:08 UTC  CROP  P09 P09_c01.jpg scan_box=256,816,497,918 size=700x296 on=G02
2026-12-03 20:08:08 UTC  CROP  P10 P10_c01.jpg scan_box=998,881,1279,996 size=700x286
2026-12-03 20:08:09 UTC  CROP  P15 P15_c01.jpg scan_box=546,2003,704,2079 size=700x337
2026-12-03 20:08:33 UTC  READINGS  places=8 letters=8 seen_sha256=a4aa20ee7c38d118213e52b65ef071c58e416d29447993bdcdd8da08cf5e0c40
2026-12-03 20:09:06 UTC  APPLY  places=8 changed=6 page_sha256=ffaf1d4fcdd2cec0580eb4bd655196e5e7cad7c9ab3e802887f9798eca96edcd answers_sha256=9a1e02d133bc24b3586e8e5e3b99d38a8df920799b26265684273b08465ab262 unknown_commands=0
2026-12-03 20:09:06 UTC  DONE  all conditions hold
2026-12-03 20:13:36 UTC  DONE  all conditions hold
```
