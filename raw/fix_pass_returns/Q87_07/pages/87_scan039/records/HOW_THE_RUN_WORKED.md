# How the run worked: Q87_07_87_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_07_87_039

Page: cote 87, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:19 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=9
2026-12-02 13:01:21 UTC  CROP  P01 P01_c01.jpg scan_box=349,158,567,221 size=700x202
2026-12-02 13:01:21 UTC  CROP  P02 P02_c01.jpg scan_box=212,246,433,330 size=700x266
2026-12-02 13:01:21 UTC  CROP  P05 P05_c01.jpg scan_box=465,1237,575,1302 size=700x414
2026-12-02 13:01:22 UTC  CROP  P08 P08_c01.jpg scan_box=1293,1823,1526,1950 size=700x382
2026-12-02 13:01:22 UTC  CROP  P09 P09_c01.jpg scan_box=301,1990,533,2111 size=700x365
2026-12-02 13:01:22 UTC  CROP  P06 P06_c01.jpg scan_box=497,1465,772,1550 size=700x216 on=G03
2026-12-02 13:01:46 UTC  READINGS  places=5 letters=9 seen_sha256=b9a1342e3fe2a41abf5dfdb2ad37522e001222dc793e254cda8b6b4834cc57c6
2026-12-02 13:02:48 UTC  APPLY  places=5 changed=1 page_sha256=b9f929d062a4ee7d3119895a14d0a6d9237756376c444ca3765b2ed2f6c8c6cc answers_sha256=a7d58fa79089cdccc23137ac0a2d9122df97962c4b2fbcb1f53a04b96902427c unknown_commands=0
2026-12-02 13:02:48 UTC  DONE  all conditions hold
2026-12-02 13:30:08 UTC  DONE  all conditions hold
```
