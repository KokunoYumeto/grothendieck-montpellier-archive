# How the run worked: Q157x2_54_157-2_269

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_54_157-2_269

Page: cote 157-2, scan 269. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:38 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=21
2026-12-03 15:41:09 UTC  CROP  P01 P01_c01.jpg scan_box=315,48,1200,140 size=700x73
2026-12-03 15:41:10 UTC  CROP  P04 P04_c01.jpg scan_box=401,225,747,310 size=700x172
2026-12-03 15:41:10 UTC  CROP  P10 P10_c01.jpg scan_box=747,769,1368,867 size=700x110
2026-12-03 15:41:11 UTC  CROP  P14 P14_c01.jpg scan_box=508,1665,935,1804 size=700x228
2026-12-03 15:41:12 UTC  CROP  P14 P14_c02.jpg scan_box=1043,1656,1614,1787 size=700x161
2026-12-03 15:41:13 UTC  CROP  P15 P15_c01.jpg scan_box=1404,1883,1509,1966 size=700x553 on=G06
2026-12-03 15:41:13 UTC  CROP  P17 P17_c01.jpg scan_box=260,2206,433,2290 size=700x340
2026-12-03 15:41:14 UTC  CROP  P18 P18_c01.jpg scan_box=793,2133,991,2216 size=700x293
2026-12-03 15:41:15 UTC  CROP  P21 P21_c01.jpg scan_box=1098,2297,1655,2354 size=700x72
2026-12-03 15:42:18 UTC  CROP  P22 P22_c01.jpg scan_box=18,1804,695,2337 size=700x551 on=G06
2026-12-03 15:42:19 UTC  CROP  P14 P14_c03.jpg scan_box=903,1657,1025,1763 size=700x608
2026-12-03 15:42:55 UTC  CROP  P22 P22_c02.jpg scan_box=311,1805,709,2141 size=700x591 on=G06
2026-12-03 15:43:59 UTC  READINGS  places=9 letters=9 seen_sha256=42fde70bbcf1ab33fe12271dd6ed6c65bda478725e133bc2835a8a3461499c01
2026-12-03 15:45:31 UTC  CROP-REFUSED  P18 used=12 cap=12
2026-12-03 15:46:55 UTC  APPLY  places=9 changed=6 page_sha256=5f2a8b74015c4dff55d90b2fcdb7bbfb5a0f2b68513ac3de46d2187931c062a7 answers_sha256=77825379aebd0ef46a36f1692e007194e2c4990f5e0ed916e964c8997eaa36eb unknown_commands=0
2026-12-03 15:46:55 UTC  DONE  all conditions hold
```
