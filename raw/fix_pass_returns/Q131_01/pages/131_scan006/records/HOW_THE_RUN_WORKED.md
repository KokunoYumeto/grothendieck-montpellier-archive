# How the run worked: Q131_01_131_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_01_131_006

Page: cote 131, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:19 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-02 08:34:35 UTC  CROP  P01 P01_c01.jpg scan_box=1035,63,1096,117 size=700x620
2026-12-02 08:34:35 UTC  CROP  P02 P02_c01.jpg scan_box=1141,61,1199,112 size=700x616
2026-12-02 08:34:51 UTC  CROP  X01 X01_c01.jpg scan_box=1120,45,1672,226 size=700x230 on=page.jpg
2026-12-02 08:34:52 UTC  READINGS  places=2 letters=4 seen_sha256=5bc0f0ebd1f68386071edeed5f6b654714377569b7d290331c5145c9c298a583
2026-12-02 08:35:06 UTC  APPLY  places=2 changed=0 page_sha256=c49ecaedbce4bdddcffbb060b22b542fcec4dfbc441d3f9493829a55930a8be9 answers_sha256=4e2b28425a37862a16d1bc6f7a25ba0d54fd8f5a6a975423a248a589ffbd6958 unknown_commands=0
2026-12-02 08:35:06 UTC  DONE  all conditions hold
2026-12-02 09:05:01 UTC  DONE  all conditions hold
```
