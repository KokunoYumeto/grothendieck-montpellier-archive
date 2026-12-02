# How the run worked: Q10s_03_10_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_03_10_051

Page: cote 10, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:31 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=10
2026-12-02 16:04:39 UTC  CROP  P01 P01_c01.jpg scan_box=229,369,732,434 size=700x90
2026-12-02 16:04:39 UTC  CROP  P01 P01_c02.jpg scan_box=724,290,868,355 size=700x316
2026-12-02 16:04:39 UTC  CROP  P02 P02_c01.jpg scan_box=475,583,587,643 size=700x375
2026-12-02 16:04:39 UTC  CROP  P07 P07_c01.jpg scan_box=1164,1169,1271,1242 size=700x478
2026-12-02 16:04:40 UTC  CROP  P09 P09_c01.jpg scan_box=1605,1279,1674,1347 size=700x690
2026-12-02 16:04:40 UTC  CROP  P10 P10_c01.jpg scan_box=373,1515,693,1589 size=700x162
2026-12-02 16:04:40 UTC  CROP  P10 P10_c02.jpg scan_box=838,1579,1014,1649 size=700x278
2026-12-02 16:25:06 UTC  READINGS  places=5 letters=6 seen_sha256=23b659a0bc646bc1e8349037878bb3a0f2c291bf0b847b92dba32d34fedf1e83
2026-12-02 16:25:53 UTC  CROP  X01 X01_c01.jpg scan_box=370,1018,517,1062 size=700x210 on=G03
2026-12-02 16:27:26 UTC  APPLY  places=5 changed=2 page_sha256=eb1a5b78e62d5fd1636d465329de02dce9448f744841be3c199f9c809e8f48a4 answers_sha256=0e7b14ae5f109048b367221d1fc61067188b4afe1c4902365a2400f7be942199 unknown_commands=0
2026-12-02 16:27:26 UTC  DONE  all conditions hold
2026-12-02 16:29:01 UTC  DONE  all conditions hold
```
