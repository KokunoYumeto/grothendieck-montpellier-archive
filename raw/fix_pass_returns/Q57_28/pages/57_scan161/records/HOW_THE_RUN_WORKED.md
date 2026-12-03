# How the run worked: Q57_28_57_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_28_57_161

Page: cote 57, scan 161. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:27 UTC  PLACES  places=2 pictures=5 his=0 placed_by_map=20
2026-12-03 15:21:00 UTC  CROP  P21 P21_c01.jpg scan_box=1505,345,1795,506 size=700x389 on=page.jpg
2026-12-03 15:21:00 UTC  CROP  P22 P22_c01.jpg scan_box=1505,1321,1638,1438 size=700x616 on=page.jpg
2026-12-03 15:21:00 UTC  CROP  X01 X01_c01.jpg scan_box=924,322,1440,439 size=700x159 on=G01
2026-12-03 15:21:01 UTC  CROP  X02 X02_c01.jpg scan_box=923,1683,1642,1788 size=700x102 on=page.jpg
2026-12-03 15:21:19 UTC  READINGS  places=2 letters=4 seen_sha256=01e11fdacedacb72996e0a3f703afc87f4db4b8bad6d4e0f615c0dea1353b6d0
2026-12-03 15:21:57 UTC  CROP  P18 P18_c01.jpg scan_box=1437,1691,1642,1784 size=700x318 on=page.jpg
2026-12-03 15:22:49 UTC  APPLY  places=2 changed=2 page_sha256=5ad147edf779b86f9c1ff77ffe5d3b3eb68f0c59cf7e9500e53467100195afba answers_sha256=aa625b2cb10fb9a70723a61aa4ca88fa0b95438a464b74ba22cd0541f281e04a unknown_commands=0
2026-12-03 15:22:49 UTC  DONE  all conditions hold
2026-12-03 15:23:26 UTC  DONE  all conditions hold
```
