# How the run worked: Q157x5_03_157-5_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_03_157-5_015

Page: cote 157-5, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:02:24 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 17:02:56 UTC  CROP  P01 P01_c01.jpg scan_box=296,410,395,483 size=700x516
2026-12-03 17:02:56 UTC  CROP  P01 P01_c02.jpg scan_box=770,1534,975,1614 size=700x273
2026-12-03 17:03:47 UTC  READINGS  places=1 letters=1 seen_sha256=773688476b5ef54356fc4088d8ce10d66e0a4d689c9e24bbb6956d8203e96f2d
2026-12-03 17:04:06 UTC  CROP  P01 P01_c03.jpg scan_box=1401,350,1509,418 size=700x441
2026-12-03 17:04:26 UTC  APPLY  places=1 changed=1 page_sha256=d623f55460736298bbc116da00296e1b3c73385cb97dc341f7e638035a465d7d answers_sha256=0425268f4b71629e4c4e0f2792ce2d361e4b1aa7997166a59dc50692bb77805a unknown_commands=0
2026-12-03 17:04:26 UTC  DONE  all conditions hold
2026-12-03 17:19:33 UTC  DONE  all conditions hold
```
