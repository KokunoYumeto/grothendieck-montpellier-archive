# How the run worked: Q119_02_119_251

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_02_119_251

Page: cote 119, scan 251. Written by tools/done.py from out/progress.log, 2026-12-02 19:41:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:59 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=5
2026-12-02 19:37:14 UTC  CROP  P01 P01_c01.jpg scan_box=735,488,853,545 size=700x338
2026-12-02 19:37:14 UTC  CROP  P02 P02_c01.jpg scan_box=1021,502,1112,549 size=700x362
2026-12-02 19:37:16 UTC  CROP  P03 P03_c01.jpg scan_box=1227,501,1280,546 size=700x594
2026-12-02 19:37:16 UTC  CROP  P04 P04_c01.jpg scan_box=1243,497,1306,547 size=700x556
2026-12-02 19:37:26 UTC  READINGS  places=3 letters=6 seen_sha256=4c1f5896d84aa43d4670f2bb8dafac2c29d608946f71636c2ce6ca74589426d2
2026-12-02 19:37:52 UTC  APPLY  places=3 changed=3 page_sha256=6f394f9d682094015ec99913f339954f154f46b6786a44799fbb7212f68c5746 answers_sha256=0d7a44d63c3c25e455e2746a8798be5ce043dfcd24dc5a3cfcf59b8bc2eddbbb unknown_commands=0
2026-12-02 19:37:53 UTC  DONE  all conditions hold
2026-12-02 19:41:37 UTC  DONE  all conditions hold
```
