# How the run worked: Q12s_05_12_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_05_12_085

Page: cote 12, scan 85. Written by tools/done.py from out/progress.log, 2026-12-02 16:26:25 UTC.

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
| INK | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:04:32 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=6
2026-12-02 16:22:49 UTC  CROP  P01 P01_c01.jpg scan_box=1221,491,1608,578 size=700x157
2026-12-02 16:22:49 UTC  CROP  P01 P01_c02.jpg scan_box=420,568,782,642 size=700x143
2026-12-02 16:22:49 UTC  CROP  P02 P02_c01.jpg scan_box=585,856,846,911 size=700x148
2026-12-02 16:22:49 UTC  CROP  P03 P03_c01.jpg scan_box=224,1428,735,1502 size=700x101
2026-12-02 16:22:50 UTC  CROP  X01 X01_c01.jpg scan_box=583,1944,915,2003 size=700x124 on=G04
2026-12-02 16:23:41 UTC  READINGS  places=3 letters=4 seen_sha256=afce5f0ccd9c42af00bd90d18e6f05b58987fd29559b934dbd99caf4f9ff8f72
2026-12-02 16:25:36 UTC  APPLY  places=3 changed=1 page_sha256=63a66e11ba33c54146a2eac8954a9760d762efeb42e3fbea04762af42d43c921 answers_sha256=e185e00e795422bd784aa8e836eedd7fff4c104ef680c94c5d41c01415dfdb33 unknown_commands=0
2026-12-02 16:25:36 UTC  DONE  all conditions hold
2026-12-02 16:26:25 UTC  DONE  all conditions hold
```
