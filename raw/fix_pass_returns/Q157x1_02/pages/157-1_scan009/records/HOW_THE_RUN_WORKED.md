# How the run worked: Q157x1_02_157-1_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_02_157-1_009

Page: cote 157-1, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 18:20:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:18:01 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=21
2026-12-03 18:18:29 UTC  CROP  P01 P01_c01.jpg scan_box=324,205,676,322 size=700x233
2026-12-03 18:18:30 UTC  CROP  P03 P03_c01.jpg scan_box=237,428,412,562 size=700x536
2026-12-03 18:18:30 UTC  CROP  P10 P10_c01.jpg scan_box=520,1271,658,1370 size=700x502
2026-12-03 18:18:30 UTC  CROP  P18 P18_c01.jpg scan_box=1046,1529,1252,1631 size=700x347
2026-12-03 18:18:43 UTC  CROP  P01 P01_c02.jpg scan_box=214,210,496,312 size=700x253
2026-12-03 18:18:43 UTC  CROP  P18 P18_c02.jpg scan_box=1163,1511,1327,1619 size=700x461
2026-12-03 18:19:12 UTC  READINGS  places=4 letters=4 seen_sha256=8a9e3034c1940347f05ce350a6ade3c76c3e6a9b8a6342c2262e8caafbba155f
2026-12-03 18:19:59 UTC  CROP  X01 X01_c01.jpg scan_box=968,695,1190,816 size=700x382 on=G01
2026-12-03 18:20:47 UTC  APPLY  places=4 changed=4 page_sha256=624c793710c865cd6f38b5bc11d979bf8f1ac486484f4fbd95a9b6b430345131 answers_sha256=4329859a434e004c626bb82c4f55d00bdb18453146a0933ac9842996a5c12715 unknown_commands=0
2026-12-03 18:20:47 UTC  DONE  all conditions hold
```
