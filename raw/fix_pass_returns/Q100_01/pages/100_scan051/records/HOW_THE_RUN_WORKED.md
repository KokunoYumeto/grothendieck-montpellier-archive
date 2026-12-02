# How the run worked: Q100_01_100_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_01_100_051

Page: cote 100, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 5 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:54 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=4
2026-12-02 12:58:31 UTC  CROP  P02 P02_c01.jpg scan_box=1469,205,1546,265 size=700x545
2026-12-02 12:58:31 UTC  CROP  P03 P03_c01.jpg scan_box=373,266,449,325 size=700x543
2026-12-02 12:58:31 UTC  CROP  P04 P04_c01.jpg scan_box=562,26,915,163 size=700x272 on=page.jpg
2026-12-02 12:58:32 UTC  CROP  P05 P05_c01.jpg scan_box=569,30,915,160 size=700x263 on=page.jpg
2026-12-02 12:58:32 UTC  CROP  P06 P06_c01.jpg scan_box=91,448,323,638 size=700x573 on=page.jpg
2026-12-02 12:59:04 UTC  CROP  P04 P04_c02.jpg scan_box=771,49,866,125 size=700x560 on=page.jpg
2026-12-02 12:59:05 UTC  CROP  P06 P06_c02.jpg scan_box=136,467,311,536 size=700x276 on=page.jpg
2026-12-02 12:59:24 UTC  READINGS  places=5 letters=10 seen_sha256=7d84394ecb36f2e92dd3dead9712d35ca2bacafe9be35d5e3c38007c1d631ffd
2026-12-02 13:00:17 UTC  CROP  P05 P05_c02.jpg scan_box=102,455,315,627 size=700x565 on=page.jpg
2026-12-02 13:00:17 UTC  CROP  P06 P06_c03.jpg scan_box=668,34,912,148 size=700x327 on=page.jpg
2026-12-02 13:00:18 UTC  READINGS  places=5 letters=10 seen_sha256=d9f954ba846911f329dc15d725cb57a832f3234fa0664056aba1156c48802596
2026-12-02 13:00:48 UTC  APPLY  places=5 changed=0 page_sha256=0b52018d9cfcdb16601de5790787a736f33d5fbab52c1f31ef8ac421bb4a7382 answers_sha256=fa37209484abc59f7a1e0b7a0b474380e236935474e2800d12822af8e7240949 unknown_commands=2
2026-12-02 13:00:48 UTC  DONE  all conditions hold
2026-12-02 13:03:50 UTC  DONE  all conditions hold
2026-12-02 13:18:12 UTC  APPLY  places=5 changed=0 page_sha256=0b52018d9cfcdb16601de5790787a736f33d5fbab52c1f31ef8ac421bb4a7382 answers_sha256=b648ee1eb6dd5964a7a5f24b3344a0838499ffcafee2e0c8f015e31c629c29b1 unknown_commands=2
2026-12-02 13:18:12 UTC  DONE  all conditions hold
2026-12-02 13:18:41 UTC  DONE  all conditions hold
```
