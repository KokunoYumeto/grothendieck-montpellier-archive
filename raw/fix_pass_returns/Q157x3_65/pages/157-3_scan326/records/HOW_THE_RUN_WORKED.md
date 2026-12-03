# How the run worked: Q157x3_65_157-3_326

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_65_157-3_326

Page: cote 157-3, scan 326. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:13:28 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=9
2026-12-03 20:13:36 UTC  CROP  P02 P02_c01.jpg scan_box=1206,132,1433,218 size=700x265
2026-12-03 20:13:36 UTC  CROP  P05 P05_c01.jpg scan_box=1132,544,1444,635 size=700x204
2026-12-03 20:13:36 UTC  CROP  P05 P05_c02.jpg scan_box=979,618,1272,709 size=700x217
2026-12-03 20:13:36 UTC  CROP  P06 P06_c01.jpg scan_box=182,1684,547,1833 size=700x286 on=page.jpg
2026-12-03 20:13:36 UTC  CROP  P07 P07_c01.jpg scan_box=33,1773,558,1937 size=700x219 on=page.jpg
2026-12-03 20:13:36 UTC  CROP  P08 P08_c01.jpg scan_box=26,1833,532,2008 size=700x242 on=page.jpg
2026-12-03 20:13:36 UTC  CROP  P09 P09_c01.jpg scan_box=14,1888,551,2093 size=700x267 on=page.jpg
2026-12-03 20:13:36 UTC  CROP  P09 P09_c02.jpg scan_box=22,2011,577,2194 size=700x231 on=page.jpg
2026-12-03 20:13:57 UTC  READINGS  places=6 letters=6 seen_sha256=f9debb9802deebe0a8e909795be8cbb2434786feee147ee57c599fa30a59d5fa
2026-12-03 20:14:06 UTC  CROP  X01 X01_c01.jpg scan_box=1083,619,1278,704 size=700x305 on=G02
2026-12-03 20:14:06 UTC  CROP  P03 P03_c01.jpg scan_box=1393,211,1506,294 size=700x514
2026-12-03 20:14:06 UTC  CROP  P04 P04_c01.jpg scan_box=1228,322,1360,396 size=700x392
2026-12-03 20:14:28 UTC  APPLY  places=6 changed=6 page_sha256=ecd2fa0877f65f2766467d2e9e0dff8a3a23ece2eda82194e26c35488b3172d5 answers_sha256=c5d6a721f4fe11890af8f813908291d458c78acd040ffff489c0dce998260654 unknown_commands=0
2026-12-03 20:14:28 UTC  DONE  all conditions hold
2026-12-03 20:14:58 UTC  DONE  all conditions hold
```
