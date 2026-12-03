# How the run worked: Q29_27_29_182

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_27_29_182

Page: cote 29, scan 182. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:29:54 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=12
2026-12-03 14:30:38 UTC  CROP  P02 P02_c01.jpg scan_box=727,210,1339,329 size=700x136
2026-12-03 14:30:38 UTC  CROP  P03 P03_c01.jpg scan_box=556,333,958,451 size=700x205
2026-12-03 14:30:38 UTC  CROP  P04 P04_c01.jpg scan_box=592,570,894,657 size=700x202
2026-12-03 14:30:38 UTC  CROP  P05 P05_c01.jpg scan_box=595,647,929,726 size=700x166
2026-12-03 14:30:39 UTC  CROP  P05 P05_c02.jpg scan_box=1094,635,1449,717 size=700x162
2026-12-03 14:30:39 UTC  CROP  P06 P06_c01.jpg scan_box=272,768,727,880 size=700x172
2026-12-03 14:30:39 UTC  CROP  P08 P08_c01.jpg scan_box=860,1006,1336,1100 size=700x138
2026-12-03 14:30:39 UTC  CROP  P10 P10_c01.jpg scan_box=775,1130,995,1205 size=700x239
2026-12-03 14:30:39 UTC  CROP  P11 P11_c01.jpg scan_box=936,1255,1638,1395 size=700x140
2026-12-03 14:30:39 UTC  CROP  P12 P12_c01.jpg scan_box=332,1518,684,1631 size=700x225
2026-12-03 14:31:44 UTC  READINGS  places=10 letters=20 seen_sha256=7e0f11db360f496edd14cd8b5dce97a4d3a77b8acd3fdffbf9b104b3110358aa
2026-12-03 14:32:53 UTC  CROP  X01 X01_c01.jpg scan_box=1253,165,1617,235 size=700x135 on=G01
2026-12-03 14:32:53 UTC  CROP  X01 X01_c02.jpg scan_box=247,229,809,319 size=700x112 on=G01
2026-12-03 14:32:53 UTC  CROP  X02 X02_c01.jpg scan_box=645,156,1097,236 size=700x124 on=G01
2026-12-03 14:35:17 UTC  CROP  X03 X03_c01.jpg scan_box=946,216,1407,326 size=700x167 on=G01
2026-12-03 14:36:09 UTC  APPLY  places=10 changed=7 page_sha256=6656d08461bf5cac85249eb2a33da31b98473cb7f3d846fddeaaf93fa76996ca answers_sha256=17b4bbdab5ea1025b23c53341946f4fea187b6ca51f7be6f0771f1eaa09109f6 unknown_commands=0
2026-12-03 14:36:09 UTC  DONE  all conditions hold
2026-12-03 14:45:37 UTC  DONE  all conditions hold
```
