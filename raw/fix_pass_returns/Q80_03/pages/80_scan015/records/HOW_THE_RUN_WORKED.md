# How the run worked: Q80_03_80_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_03_80_015

Page: cote 80, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:43 UTC  PLACES  places=6 pictures=1 his=0 placed_by_map=0
2026-12-02 11:40:55 UTC  CROP  P02 P02_c01.jpg scan_box=708,328,788,408 size=700x700 on=page.jpg
2026-12-02 11:40:55 UTC  CROP  P04 P04_c01.jpg scan_box=564,408,632,485 size=618x700 on=page.jpg
2026-12-02 11:40:55 UTC  CROP  P06 P06_c01.jpg scan_box=598,518,692,584 size=700x491 on=page.jpg
2026-12-02 11:40:56 UTC  CROP  P08 P08_c01.jpg scan_box=734,530,811,607 size=700x700 on=page.jpg
2026-12-02 11:40:56 UTC  CROP  P09 P09_c01.jpg scan_box=824,422,904,502 size=700x700 on=page.jpg
2026-12-02 11:40:56 UTC  CROP  P10 P10_c01.jpg scan_box=1074,343,1165,423 size=700x615 on=page.jpg
2026-12-02 11:41:30 UTC  READINGS  places=6 letters=12 seen_sha256=cf3983502e207cf2eab963f0dff2bf1553704550c6452a3e7606e211f227dfe3
2026-12-02 11:42:01 UTC  APPLY  places=6 changed=0 page_sha256=45da46ea774903fd9e6826a569e6a57e623a8ddf4242248753d08ccdd460712c answers_sha256=c7d5b056935578e2d508084686949bc4960ecda491857fc9d014afa7fbd2cb83 unknown_commands=0
2026-12-02 11:42:01 UTC  DONE  all conditions hold
2026-12-02 12:10:52 UTC  DONE  all conditions hold
```
