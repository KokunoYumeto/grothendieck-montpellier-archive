# How the run worked: Q80_11_80_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_11_80_067

Page: cote 80, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 12:38:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:11 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=5
2026-12-02 12:29:43 UTC  CROP  P01 P01_c01.jpg scan_box=403,85,475,137 size=700x506
2026-12-02 12:29:44 UTC  CROP  P02 P02_c01.jpg scan_box=498,139,675,231 size=700x364
2026-12-02 12:29:45 UTC  CROP  P03 P03_c01.jpg scan_box=1340,185,1433,252 size=700x504
2026-12-02 12:29:45 UTC  CROP  P05 P05_c01.jpg scan_box=1398,266,1657,385 size=700x322
2026-12-02 12:30:13 UTC  READINGS  places=4 letters=8 seen_sha256=19af7070b5d2ccb22bdf3dfd6b6df3551cc9d2d3589118acc773c25352fe6ab8
2026-12-02 12:30:29 UTC  CROP  X01 X01_c01.jpg scan_box=239,745,658,901 size=700x261 on=page.jpg
2026-12-02 12:31:06 UTC  APPLY  places=4 changed=2 page_sha256=3b279c5dab6fc071e8ea159ed6ab36cb50bf88039c1433357e535c9a757ef36c answers_sha256=41965a89fd7d62c76cdad454d1c1a608e54a5de40ab37c500b229469559fe0cb unknown_commands=0
2026-12-02 12:31:06 UTC  DONE  all conditions hold
2026-12-02 12:38:16 UTC  DONE  all conditions hold
```
