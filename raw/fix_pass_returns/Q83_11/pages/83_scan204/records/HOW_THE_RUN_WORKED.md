# How the run worked: Q83_11_83_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_11_83_204

Page: cote 83, scan 204. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:29 UTC  PLACES  places=5 pictures=9 his=0 placed_by_map=28
2026-12-03 15:31:22 UTC  CROP  P09 P09_c01.jpg scan_box=649,333,1122,417 size=700x124
2026-12-03 15:31:22 UTC  CROP  P13 P13_c01.jpg scan_box=1547,635,1682,686 size=700x264
2026-12-03 15:31:23 UTC  CROP  P17 P17_c01.jpg scan_box=1052,919,1112,975 size=700x653
2026-12-03 15:31:23 UTC  CROP  P24 P24_c01.jpg scan_box=328,1752,626,1807 size=700x129
2026-12-03 15:31:23 UTC  CROP  P27 P27_c01.jpg scan_box=1254,1998,1376,2040 size=700x241
2026-12-03 15:32:09 UTC  READINGS  places=5 letters=5 seen_sha256=db4c987b7f1bf478324d50215b75b5fa773af515557cf0569ccfbe7cbd7d79b8
2026-12-03 15:33:06 UTC  CROP  X01 X01_c01.jpg scan_box=1117,1514,1340,1562 size=700x151 on=G06
2026-12-03 15:33:06 UTC  CROP  X02 X02_c01.jpg scan_box=721,1829,837,1877 size=700x290 on=G07
2026-12-03 15:33:53 UTC  APPLY  places=5 changed=7 page_sha256=f352e58fbe38f9ca22af04bea2ac9356c567bb0d6b8b6340e49b19a3339a119e answers_sha256=8c81c8bd5c5178b6e94e83dfc7bb5543db2bba1153442b7fa0c8b1965b920f3a unknown_commands=0
2026-12-03 15:33:53 UTC  DONE  all conditions hold
```
