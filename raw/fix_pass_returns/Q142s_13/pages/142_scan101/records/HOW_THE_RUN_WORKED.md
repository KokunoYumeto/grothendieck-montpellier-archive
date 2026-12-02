# How the run worked: Q142s_13_142_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_13_142_101

Page: cote 142, scan 101. Written by tools/done.py from out/progress.log, 2026-12-02 16:36:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:25 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=27
2026-12-02 15:56:17 UTC  CROP  P03 P03_c01.jpg scan_box=379,227,555,316 size=700x354
2026-12-02 15:56:17 UTC  CROP  P06 P06_c01.jpg scan_box=1002,221,1142,294 size=700x365
2026-12-02 15:56:17 UTC  CROP  P15 P15_c01.jpg scan_box=1120,850,1396,962 size=700x284
2026-12-02 15:56:17 UTC  CROP  P25 P25_c01.jpg scan_box=295,2072,680,2170 size=700x178
2026-12-02 15:56:18 UTC  CROP  P33 P33_c01.jpg scan_box=7,11,715,622 size=700x604 on=page.jpg
2026-12-02 15:56:18 UTC  CROP  P34 P34_c01.jpg scan_box=7,912,531,1567 size=560x700 on=page.jpg
2026-12-02 15:56:18 UTC  CROP  P34 P34_c02.jpg scan_box=7,1407,411,2053 size=438x700 on=page.jpg
2026-12-02 15:56:18 UTC  CROP  P09 P09_c01.jpg scan_box=999,686,1166,747 size=700x256 on=G02
2026-12-02 15:59:04 UTC  READINGS  places=6 letters=6 seen_sha256=2bced0b9ad698dcaed7b50f028b685740fb0d0c765153d8f95dce10381d0d8f3
2026-12-02 16:01:02 UTC  CROP  X01 X01_c01.jpg scan_box=253,2136,397,2236 size=700x486 on=G05
2026-12-02 16:01:02 UTC  CROP  P17 P17_c01.jpg scan_box=343,1197,871,1323 size=700x167 on=G03
2026-12-02 16:04:17 UTC  CROP  X02 X02_c01.jpg scan_box=690,2237,994,2316 size=700x182 on=G05
2026-12-02 16:26:17 UTC  APPLY  places=6 changed=8 page_sha256=c0dd5d05975313b636541205fd2f9c17f4ed82c28c21004a2269c9cd801ee58c answers_sha256=b4ea0d056bdc350baa61195d453399f1834a7a3bc3f94a1a11ac0add65e7f5a9 unknown_commands=0
2026-12-02 16:26:17 UTC  DONE-NOT-YET  1 missing
2026-12-02 16:26:30 UTC  CROP  X03 X03_c01.jpg scan_box=709,512,882,612 size=700x405 on=G02
2026-12-02 16:27:13 UTC  APPLY  places=6 changed=7 page_sha256=2e65b49ec7d5857d3fce78702dedc472a4894ab126408e5d0a7ef47a3aab8967 answers_sha256=b4ea0d056bdc350baa61195d453399f1834a7a3bc3f94a1a11ac0add65e7f5a9 unknown_commands=0
2026-12-02 16:27:13 UTC  DONE  all conditions hold
2026-12-02 16:36:42 UTC  DONE  all conditions hold
```
