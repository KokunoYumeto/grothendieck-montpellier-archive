# How the run worked: P79_14_79_190

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_14_79_190

Page: cote 79, scan 190. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:00:04 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=7
2026-12-02 08:00:52 UTC  CROP  P01 P01_c01.jpg scan_box=397,135,844,245 size=700x172
2026-12-02 08:00:52 UTC  CROP  P03 P03_c01.jpg scan_box=1377,139,1530,220 size=700x371
2026-12-02 08:00:52 UTC  CROP  P07 P07_c01.jpg scan_box=1059,313,1324,390 size=700x203
2026-12-02 08:00:52 UTC  CROP  P08 P08_c01.jpg scan_box=22,278,286,654 size=491x700 on=G01
2026-12-02 08:00:52 UTC  CROP  P08 P08_c02.jpg scan_box=154,105,420,462 size=522x700 on=G01
2026-12-02 08:01:46 UTC  CROP  P08 P08_c03.jpg scan_box=262,279,367,387 size=681x700 on=G01
2026-12-02 08:02:29 UTC  READINGS  places=4 letters=8 seen_sha256=bb25c0f70bbb5fadb8221e85dec8f7c59155a1a5d61f4bf206b69d61cff28c98
2026-12-02 08:04:04 UTC  APPLY  places=4 changed=4 page_sha256=34221721ffba418384cd7c13f0d273ced6cd2ab2e1daad15c1e730208bf9b84f answers_sha256=5b71e94a4474cf1e7b584e84d29da1d737106f946ced165a52ed87571285038c unknown_commands=0
2026-12-02 08:04:04 UTC  DONE  all conditions hold
2026-12-02 08:33:56 UTC  DONE  all conditions hold
```
