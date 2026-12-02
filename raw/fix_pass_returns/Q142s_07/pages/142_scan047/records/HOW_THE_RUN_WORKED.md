# How the run worked: Q142s_07_142_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_07_142_047

Page: cote 142, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:38:21 UTC  PLACES  places=4 pictures=7 his=0 placed_by_map=12
2026-12-02 15:39:42 UTC  CROP  P02 P02_c01.jpg scan_box=1288,235,1663,348 size=700x211
2026-12-02 15:39:42 UTC  CROP  P08 P08_c01.jpg scan_box=1056,1364,1534,1495 size=700x192
2026-12-02 15:39:42 UTC  CROP  P08 P08_c02.jpg scan_box=1243,1406,1667,1550 size=700x238
2026-12-02 15:39:43 UTC  CROP  P17 P17_c01.jpg scan_box=1014,2100,1527,2343 size=700x332 on=G06
2026-12-02 15:39:43 UTC  CROP  P15 P15_c01.jpg scan_box=931,594,1359,801 size=700x339 on=G02
2026-12-02 15:40:38 UTC  READINGS  places=4 letters=5 seen_sha256=7ee75af48720b967a126fe0671e1112377ebd8f706850eaab954c4ce23857937
2026-12-02 15:41:28 UTC  CROP  P12 P12_c01.jpg scan_box=896,2056,1026,2137 size=700x436 on=G06
2026-12-02 15:41:28 UTC  CROP  P03 P03_c01.jpg scan_box=942,499,1163,624 size=700x396 on=G02
2026-12-02 15:41:28 UTC  CROP  X01 X01_c01.jpg scan_box=11,7,470,661 size=491x700 on=page.jpg
2026-12-02 15:43:40 UTC  APPLY  places=4 changed=0 page_sha256=0a69022ea32efd08b0dd38e5019ab1d747b6178935d23f0d609b5282fe9098f7 answers_sha256=5ba9cca462afe42d9b03b75441647f7698528a516a2d9ea10099d2fe815947d5 unknown_commands=0
2026-12-02 15:43:40 UTC  DONE  all conditions hold
```
