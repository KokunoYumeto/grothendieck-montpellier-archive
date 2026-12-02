# How the run worked: Q134x2_22_134-2_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_22_134-2_089

Page: cote 134-2, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 13:31:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:38 UTC  PLACES  places=6 pictures=4 his=2 placed_by_map=4
2026-12-02 12:51:34 UTC  CROP  P01 P01_c01.jpg scan_box=780,80,886,162 size=700x542
2026-12-02 12:51:34 UTC  CROP  P02 P02_c01.jpg scan_box=208,378,318,440 size=700x395
2026-12-02 12:51:35 UTC  CROP  P02 P02_c02.jpg scan_box=679,902,1586,1050 size=700x114
2026-12-02 12:51:36 UTC  CROP  P03 P03_c01.jpg scan_box=193,1193,936,1327 size=700x126
2026-12-02 12:51:36 UTC  CROP  P04 P04_c01.jpg scan_box=204,2012,284,2072 size=700x525
2026-12-02 12:51:37 UTC  CROP  P04 P04_c02.jpg scan_box=268,2068,412,2147 size=700x384
2026-12-02 12:51:38 UTC  CROP  P06 P06_c01.jpg scan_box=11,1970,192,2238 size=473x700
2026-12-02 12:51:39 UTC  CROP  P07 P07_c01.jpg scan_box=27,2218,156,2350 size=684x700
2026-12-02 12:52:40 UTC  READINGS  places=6 letters=11 seen_sha256=ebf828ae32b4a9c36b32b9a9aa76500c183d8c8aa52a1ae5601d73899ad4ed3a
2026-12-02 12:56:06 UTC  CROP  X01 X01_c01.jpg scan_box=474,1113,700,1190 size=700x238 on=G03
2026-12-02 12:57:22 UTC  APPLY  places=6 changed=6 page_sha256=9fe8e29e1cc5b41ae602742eea9812d756de2d5ac736f5bca48f1beffcbf1f96 answers_sha256=412f130ae9c1625d98afb5a0dbf92f751bfb573c4903cfbc9bf5e677326946d2 unknown_commands=0
2026-12-02 12:57:22 UTC  DONE  all conditions hold
2026-12-02 13:31:04 UTC  DONE  all conditions hold
```
