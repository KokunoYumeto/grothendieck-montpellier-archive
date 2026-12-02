# How the run worked: Q134x2_05_134-2_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_05_134-2_059

Page: cote 134-2, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:09:11 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=26
2026-12-02 12:09:54 UTC  CROP  P05 P05_c01.jpg scan_box=831,797,953,880 size=700x476
2026-12-02 12:09:54 UTC  CROP  P08 P08_c01.jpg scan_box=1101,1370,1243,1413 size=700x212
2026-12-02 12:09:55 UTC  CROP  P10 P10_c01.jpg scan_box=864,1432,1080,1485 size=700x172
2026-12-02 12:09:55 UTC  CROP  P12 P12_c01.jpg scan_box=188,1563,317,1651 size=700x478
2026-12-02 12:09:55 UTC  CROP  P24 P24_c01.jpg scan_box=1314,1802,1365,1882 size=446x700
2026-12-02 12:09:55 UTC  CROP  P26 P26_c01.jpg scan_box=622,1937,957,2028 size=700x190
2026-12-02 12:10:36 UTC  CROP  P28 P28_c01.jpg scan_box=19,2228,138,2338 size=700x647 on=page.jpg
2026-12-02 12:11:08 UTC  READINGS  places=7 letters=14 seen_sha256=528282d66499eefa77e2081a1289670e89136ccb7cf92f6bf44654da55441cf7
2026-12-02 12:11:48 UTC  CROP  P28 P28_c02.jpg scan_box=160,1539,406,1677 size=700x393 on=G05
2026-12-02 12:12:54 UTC  APPLY  places=7 changed=0 page_sha256=a08d4424cc56d72cd1693bc16ca3c3b089877b2ce0b84ff13617b16f12dff7a5 answers_sha256=e7002d68ca506f390731e7b15f5858ec8af932c2e93fa644346aa3de981e7cf5 unknown_commands=0
2026-12-02 12:12:55 UTC  DONE  all conditions hold
2026-12-02 12:41:26 UTC  CROP  X01 X01_c01.jpg scan_box=723,133,893,217 size=700x346 on=page.jpg
2026-12-02 12:45:48 UTC  APPLY  places=7 changed=1 page_sha256=a8f005184c48ff656cebf844c92b1dc382db00f3dbe5ac2f599ca5784ecea285 answers_sha256=e7002d68ca506f390731e7b15f5858ec8af932c2e93fa644346aa3de981e7cf5 unknown_commands=0
2026-12-02 12:45:48 UTC  DONE  all conditions hold
2026-12-02 12:54:06 UTC  DONE  all conditions hold
```
