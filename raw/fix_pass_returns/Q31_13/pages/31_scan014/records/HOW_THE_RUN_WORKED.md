# How the run worked: Q31_13_31_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_13_31_014

Page: cote 31, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:03 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 12:29:56 UTC  CROP  P01 P01_c01.jpg scan_box=1323,360,1585,452 size=700x246
2026-12-02 12:29:56 UTC  CROP  P01 P01_c02.jpg scan_box=339,578,602,673 size=700x253
2026-12-02 12:29:56 UTC  CROP  P01 P01_c03.jpg scan_box=1286,1745,1492,1849 size=700x353
2026-12-02 12:31:28 UTC  READINGS  places=1 letters=2 seen_sha256=14e8c7258ff91b006722773bdf19099c8161758d83430eb37384073e28335d09
2026-12-02 12:33:04 UTC  APPLY  places=1 changed=1 page_sha256=6787d648bbb91e05eb77669231256ecce397bb23e3a4c00d3b4a8f4ba9611f16 answers_sha256=7fd83b1c0c0099ca59985317ee16a79af3fb81ae564fb2e1f644f1731e8cfc9e unknown_commands=0
2026-12-02 12:33:04 UTC  DONE  all conditions hold
2026-12-02 12:56:56 UTC  APPLY  places=1 changed=1 page_sha256=f0c13fb5861b963f6c4e045482a1681590507ac6902f5861345a86fd17be2bb4 answers_sha256=e67fc7975d5b6691e06d586b6984602e7fbece19cc095f85ad53529e470da1fa unknown_commands=0
2026-12-02 12:56:57 UTC  DONE  all conditions hold
2026-12-02 12:58:11 UTC  DONE  all conditions hold
```
