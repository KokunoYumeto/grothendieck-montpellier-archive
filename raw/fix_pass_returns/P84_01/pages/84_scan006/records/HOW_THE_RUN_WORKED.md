# How the run worked: P84_01_84_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_01_84_006

Page: cote 84, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 08:26:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:14:25 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=6
2026-12-02 08:15:02 UTC  CROP  P01 P01_c01.jpg scan_box=447,238,787,301 size=700x130
2026-12-02 08:15:03 UTC  CROP  P02 P02_c01.jpg scan_box=495,623,757,714 size=700x243
2026-12-02 08:15:03 UTC  CROP  P03 P03_c01.jpg scan_box=793,991,1303,1103 size=700x154
2026-12-02 08:15:03 UTC  CROP  P03 P03_c02.jpg scan_box=233,901,435,981 size=700x277
2026-12-02 08:15:03 UTC  CROP  P04 P04_c01.jpg scan_box=891,1180,1242,1268 size=700x175
2026-12-02 08:15:03 UTC  CROP  P04 P04_c02.jpg scan_box=709,1490,1102,1580 size=700x160
2026-12-02 08:15:03 UTC  CROP  P05 P05_c01.jpg scan_box=641,1638,937,1757 size=700x281
2026-12-02 08:15:03 UTC  CROP  P06 P06_c01.jpg scan_box=222,1891,582,2017 size=700x245
2026-12-02 08:15:04 UTC  CROP  P06 P06_c02.jpg scan_box=311,2023,683,2119 size=700x181
2026-12-02 08:15:04 UTC  CROP  P06 P06_c03.jpg scan_box=312,2139,752,2257 size=700x188
2026-12-02 08:15:44 UTC  READINGS  places=6 letters=12 seen_sha256=7e5f7a7f6c069a2cf31011dfcac0ad017f89461ff376c31e42b0a8d8b11e4a30
2026-12-02 08:16:56 UTC  APPLY  places=6 changed=2 page_sha256=24f2f254efa09095d19987ede3430020d6505e20b8663040cdd6fe289e0348bb answers_sha256=eac2f06763b7cdd44eb751bd4d21c800b546ea494331b825ce66790ddb6be238 unknown_commands=0
2026-12-02 08:16:56 UTC  DONE  all conditions hold
2026-12-02 08:26:35 UTC  DONE  all conditions hold
```
