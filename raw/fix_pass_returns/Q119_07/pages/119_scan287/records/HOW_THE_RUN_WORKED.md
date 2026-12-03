# How the run worked: Q119_07_119_287

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_07_119_287

Page: cote 119, scan 287. Written by tools/done.py from out/progress.log, 2026-12-03 08:21:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 21 |

| decided by | places |
|---|---|
| SKELETON | 21 |

| confidence | places |
|---|---|
| high | 21 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |
| kept, without a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:10:29 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=21
2026-12-03 08:11:18 UTC  CROP  P21 P21_c01.jpg scan_box=1116,1040,1407,1165 size=700x301
2026-12-03 08:12:05 UTC  READINGS  places=21 letters=42 seen_sha256=ad145eca6f2a7d5cd27e68e3ea5c2ea2d2c87cf728c9070b5c0110096cbbce7e
2026-12-03 08:13:07 UTC  CROP  P18 P18_c01.jpg scan_box=354,870,884,911 size=700x54
2026-12-03 08:14:08 UTC  APPLY  places=21 changed=0 page_sha256=7a8e6c8518f1b88de450f2753c5d447d693833c6eb272770cea69d362bca582d answers_sha256=6cff53f91b7cc9d9816afdf088dff2de8b935f21dbab335250a8ded9ffe043d1 unknown_commands=0
2026-12-03 08:14:08 UTC  DONE  all conditions hold
2026-12-03 08:21:46 UTC  DONE  all conditions hold
```
