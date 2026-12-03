# How the run worked: Q25_25_25_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_25_25_117

Page: cote 25, scan 117. Written by tools/done.py from out/progress.log, 2026-12-03 18:39:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 4 |

Changed without a close-up: X02 (none (G02 x1.00)), P11 (none (G03 x0.96)), X06 (none (G03 x0.96)), X08 (none (G07 x1.00)).

## The log

```
2026-12-03 18:35:37 UTC  PLACES  places=3 pictures=7 his=0 placed_by_map=29
2026-12-03 18:36:26 UTC  CROP  P08 P08_c01.jpg scan_box=1392,383,1500,447 size=700x415
2026-12-03 18:36:26 UTC  CROP  P10 P10_c01.jpg scan_box=383,501,502,584 size=700x488
2026-12-03 18:36:27 UTC  CROP  P29 P29_c01.jpg scan_box=779,1979,909,2034 size=700x296
2026-12-03 18:36:28 UTC  CROP  X01 X01_c01.jpg scan_box=872,112,1073,171 size=700x205 on=G01
2026-12-03 18:36:58 UTC  READINGS  places=3 letters=3 seen_sha256=e7817764d79acb4d93c5cd5da14958dd275ae52a3fb68b395d87d66796d4c4fc
2026-12-03 18:38:22 UTC  CROP  X05 X05_c01.jpg scan_box=1355,901,1656,956 size=700x128 on=G03
2026-12-03 18:38:23 UTC  CROP  X03 X03_c01.jpg scan_box=398,515,471,583 size=700x652 on=G02
2026-12-03 18:39:09 UTC  APPLY  places=3 changed=11 page_sha256=ae9df338ae08c4af0910e71f2b32836e0f0732161c531dc58ceb8e78c65af03c answers_sha256=a9aafd93726b7b921f47da972364afc9876a0cc749228ffb23a6d2ae8c8bdf27 unknown_commands=0
2026-12-03 18:39:09 UTC  DONE-NOT-YET  1 missing
2026-12-03 18:39:21 UTC  CROP  X07 X07_c01.jpg scan_box=1230,1701,1439,1753 size=700x174 on=G06
2026-12-03 18:39:35 UTC  APPLY  places=3 changed=11 page_sha256=ae9df338ae08c4af0910e71f2b32836e0f0732161c531dc58ceb8e78c65af03c answers_sha256=a9aafd93726b7b921f47da972364afc9876a0cc749228ffb23a6d2ae8c8bdf27 unknown_commands=0
2026-12-03 18:39:35 UTC  DONE  all conditions hold
```
