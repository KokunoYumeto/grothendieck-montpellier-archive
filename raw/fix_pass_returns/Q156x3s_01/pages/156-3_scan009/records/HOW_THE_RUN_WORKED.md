# How the run worked: Q156x3s_01_156-3_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_01_156-3_009

Page: cote 156-3, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 16:00:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:48 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=12
2026-12-02 15:55:00 UTC  CROP  P02 P02_c01.jpg scan_box=761,87,1505,284 size=700x185
2026-12-02 15:55:00 UTC  CROP  P04 P04_c01.jpg scan_box=319,810,404,891 size=700x667
2026-12-02 15:55:00 UTC  CROP  P05 P05_c01.jpg scan_box=1082,763,1427,882 size=700x241
2026-12-02 15:55:01 UTC  CROP  P07 P07_c01.jpg scan_box=1112,874,1397,998 size=700x305
2026-12-02 15:55:01 UTC  CROP  P08 P08_c01.jpg scan_box=302,1120,406,1232 size=650x700
2026-12-02 15:55:01 UTC  CROP  P09 P09_c01.jpg scan_box=467,1224,621,1309 size=700x386
2026-12-02 15:55:01 UTC  CROP  P10 P10_c01.jpg scan_box=466,1941,627,2061 size=700x522
2026-12-02 15:55:01 UTC  CROP  P11 P11_c01.jpg scan_box=1185,1928,1371,2013 size=700x320
2026-12-02 15:55:01 UTC  CROP  P12 P12_c01.jpg scan_box=308,2199,435,2283 size=700x463
2026-12-02 15:55:01 UTC  CROP  X01 X01_c01.jpg scan_box=388,1033,531,1121 size=700x431 on=G02
2026-12-02 15:55:02 UTC  CROP  X02 X02_c01.jpg scan_box=1423,1191,1646,1286 size=700x298 on=G02
2026-12-02 15:57:01 UTC  READINGS  places=9 letters=10 seen_sha256=9fbb06a46f83d194cbeb3f7a615c311392ede1009bc9fe0d907cf5af066a8258
2026-12-02 15:59:37 UTC  CROP  X03 X03_c01.jpg scan_box=518,1301,833,1469 size=700x373 on=page.jpg
2026-12-02 16:00:56 UTC  APPLY  places=9 changed=6 page_sha256=d8fe0e4fe6d4744efa546f91975d6de7e7058850c69296e914f38e80970bf9ca answers_sha256=de8e27c3776382a2444874ed2078c6dc9aa8ab9cd43e03bea676b197f7752e82 unknown_commands=0
2026-12-02 16:00:56 UTC  DONE  all conditions hold
```
