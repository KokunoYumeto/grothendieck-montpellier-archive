# How the run worked: Q133_04_133_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_04_133_027

Page: cote 133, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:41 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=8
2026-12-02 13:01:01 UTC  CROP  P01 P01_c01.jpg scan_box=1331,49,1442,162 size=688x700
2026-12-02 13:01:01 UTC  CROP  P02 P02_c01.jpg scan_box=1332,200,1413,295 size=597x700
2026-12-02 13:01:02 UTC  CROP  P03 P03_c01.jpg scan_box=1427,222,1613,319 size=700x365
2026-12-02 13:01:02 UTC  CROP  P04 P04_c01.jpg scan_box=382,537,470,603 size=700x525
2026-12-02 13:01:02 UTC  CROP  P05 P05_c01.jpg scan_box=396,630,484,702 size=700x573
2026-12-02 13:01:03 UTC  CROP  P06 P06_c01.jpg scan_box=275,802,739,940 size=700x208
2026-12-02 13:01:04 UTC  CROP  P07 P07_c01.jpg scan_box=1134,1113,1233,1184 size=700x502
2026-12-02 13:01:04 UTC  CROP  P08 P08_c01.jpg scan_box=728,1247,868,1322 size=700x375
2026-12-02 13:02:08 UTC  READINGS  places=8 letters=15 seen_sha256=86f6ce8dd540c77c09739ad6a228c0237ba9742683fd8cee646f12b1162c9721
2026-12-02 13:02:44 UTC  CROP  P08 P08_c02.jpg scan_box=390,1277,472,1357 size=700x683 on=G03
2026-12-02 13:02:44 UTC  CROP  X01 X01_c01.jpg scan_box=964,322,1074,384 size=700x395 on=G01
2026-12-02 13:02:44 UTC  CROP  X02 X02_c01.jpg scan_box=1300,833,1398,895 size=700x443 on=G02
2026-12-02 13:02:45 UTC  CROP  X03 X03_c01.jpg scan_box=1236,621,1341,684 size=700x420 on=G02
2026-12-02 13:04:37 UTC  APPLY  places=8 changed=6 page_sha256=58eae62b4d1cbe5d76137a509b67e4b68165f6c553df380187f636f844f49f25 answers_sha256=4f3d46b5b08a8e8813fdcd7bfe7153d131b24cd5b69dcc2f43ae6bd40799916c unknown_commands=0
2026-12-02 13:04:37 UTC  DONE  all conditions hold
2026-12-02 13:06:17 UTC  APPLY  places=8 changed=6 page_sha256=6e7e2c3604e03ad75d057f83ad842fd6a4614b46cb0ea0c214f066f03c1a233d answers_sha256=ff739bd75dfb5c59cf94e9e7706ef1f7d16eb914860fbe1fdba99c1a1e721fca unknown_commands=0
2026-12-02 13:06:17 UTC  DONE  all conditions hold
2026-12-02 13:28:56 UTC  DONE  all conditions hold
```
