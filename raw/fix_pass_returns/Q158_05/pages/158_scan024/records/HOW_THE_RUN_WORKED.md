# How the run worked: Q158_05_158_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_05_158_024

Page: cote 158, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:31 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=10
2026-12-02 11:39:43 UTC  CROP  P01 P01_c01.jpg scan_box=528,87,1017,248 size=700x230 on=page.jpg
2026-12-02 11:39:44 UTC  CROP  P03 P03_c01.jpg scan_box=564,590,1001,728 size=700x221
2026-12-02 11:39:44 UTC  CROP  P03 P03_c02.jpg scan_box=1153,589,1259,703 size=651x700
2026-12-02 11:39:44 UTC  CROP  P04 P04_c01.jpg scan_box=261,871,739,1005 size=700x196
2026-12-02 11:39:44 UTC  CROP  P05 P05_c01.jpg scan_box=519,953,971,1231 size=700x431
2026-12-02 11:39:45 UTC  CROP  P09 P09_c01.jpg scan_box=748,1762,1143,1858 size=700x170
2026-12-02 11:39:45 UTC  CROP  P10 P10_c01.jpg scan_box=545,1987,934,2143 size=700x281
2026-12-02 11:39:45 UTC  CROP  P11 P11_c01.jpg scan_box=1137,19,1670,160 size=700x185 on=page.jpg
2026-12-02 11:40:48 UTC  READINGS  places=6 letters=10 seen_sha256=9cb0e1205771acf14326ca4c3ead6fba0e4426f40fd30afcd13f62d09a02b067
2026-12-02 11:41:42 UTC  CROP  P09 P09_c02.jpg scan_box=1291,1743,1413,1837 size=700x539
2026-12-02 11:41:42 UTC  CROP  P11 P11_c02.jpg scan_box=1481,67,1670,160 size=700x344 on=page.jpg
2026-12-02 11:43:45 UTC  APPLY  places=6 changed=2 page_sha256=28b7e829fe0b9f88fb726e6d43001c4dc11760b1ecb41d95569acad453811ab8 answers_sha256=5f7aba11749c71aa5c4089915c64ce6ed0884b4c4974c6ab8d0488ec853a9d78 unknown_commands=0
2026-12-02 11:43:45 UTC  DONE  all conditions hold
2026-12-02 12:23:13 UTC  DONE  all conditions hold
```
