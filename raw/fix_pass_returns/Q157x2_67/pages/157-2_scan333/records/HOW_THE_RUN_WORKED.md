# How the run worked: Q157x2_67_157-2_333

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_67_157-2_333

Page: cote 157-2, scan 333. Written by tools/done.py from out/progress.log, 2026-12-03 17:10:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:05:03 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=17
2026-12-03 17:05:50 UTC  CROP  P02 P02_c01.jpg scan_box=1055,555,1263,638 size=700x279 on=G02
2026-12-03 17:05:51 UTC  CROP  P02 P02_c02.jpg scan_box=1289,514,1430,619 size=700x521 on=G02
2026-12-03 17:05:52 UTC  CROP  P08 P08_c01.jpg scan_box=1259,1150,1575,1244 size=700x208
2026-12-03 17:05:52 UTC  CROP  P10 P10_c01.jpg scan_box=378,1427,624,1516 size=700x253
2026-12-03 17:05:53 UTC  CROP  P14 P14_c01.jpg scan_box=1105,1858,1232,1964 size=700x584
2026-12-03 17:05:54 UTC  CROP  P16 P16_c01.jpg scan_box=1481,2111,1588,2221 size=681x700
2026-12-03 17:05:55 UTC  CROP  P17 P17_c01.jpg scan_box=504,2228,634,2329 size=700x544
2026-12-03 17:06:44 UTC  CROP  P17 P17_c02.jpg scan_box=917,2212,1521,2301 size=700x103
2026-12-03 17:06:45 UTC  CROP  X01 X01_c01.jpg scan_box=793,393,867,435 size=700x397 on=G01
2026-12-03 17:07:31 UTC  READINGS  places=6 letters=6 seen_sha256=bc0a4fc5dde5011b5f8a41902041773c429a8a3a712c814fc90d23175338bfd7
2026-12-03 17:10:03 UTC  APPLY  places=6 changed=6 page_sha256=76d41e0b50e9989a7d72fe8b230941202e5443f83f48fc9e6e5bda5c5a510f28 answers_sha256=3707808f9acc7fda67c19dbae73890477df6ea12404f917b80f2e27f4b9d6a8a unknown_commands=0
2026-12-03 17:10:03 UTC  DONE  all conditions hold
```
