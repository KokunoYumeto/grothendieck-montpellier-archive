# How the run worked: Q91_03_91_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_03_91_020

Page: cote 91, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:46:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:05 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=20
2026-12-02 12:30:47 UTC  CROP  P01 P01_c01.jpg scan_box=500,19,969,130 size=700x166
2026-12-02 12:30:47 UTC  CROP  P02 P02_c01.jpg scan_box=597,186,909,286 size=700x224
2026-12-02 12:30:48 UTC  CROP  P02 P02_c02.jpg scan_box=1342,182,1576,282 size=700x299
2026-12-02 12:30:48 UTC  CROP  P02 P02_c03.jpg scan_box=1445,201,1685,292 size=700x265 on=G02
2026-12-02 12:30:48 UTC  CROP  P03 P03_c01.jpg scan_box=314,297,547,376 size=700x237
2026-12-02 12:30:48 UTC  CROP  P11 P11_c01.jpg scan_box=450,1594,921,1679 size=700x126
2026-12-02 12:30:48 UTC  CROP  P17 P17_c01.jpg scan_box=921,1815,1051,1880 size=700x350
2026-12-02 12:31:24 UTC  READINGS  places=6 letters=11 seen_sha256=146260b7b5fbb7d453225ce799b5b48ddbe032ca67f1030c6dbb4acfd960185c
2026-12-02 12:32:10 UTC  CROP  X01 X01_c01.jpg scan_box=523,393,610,456 size=700x507 on=G02
2026-12-02 12:32:43 UTC  CROP  X02 X02_c01.jpg scan_box=348,1463,447,1515 size=700x368 on=G04
2026-12-02 12:33:29 UTC  APPLY  places=6 changed=6 page_sha256=c92a9a27d4c2dbcff3f0c832dc6f77d03a5ace23bd48bdfb5461451b0a3ce0a1 answers_sha256=eaa2a7d11bc136560f17e092cb606f3c3bc7e73052f26b880637814024818ce5 unknown_commands=0
2026-12-02 12:33:29 UTC  DONE  all conditions hold
2026-12-02 12:46:00 UTC  DONE  all conditions hold
```
