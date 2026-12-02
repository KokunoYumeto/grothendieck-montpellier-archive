# How the run worked: Q18_02_18_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_02_18_045

Page: cote 18, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 13:10:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:42 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=8
2026-12-02 12:39:57 UTC  CROP  P02 P02_c01.jpg scan_box=1417,80,1668,161 size=700x226
2026-12-02 12:39:57 UTC  CROP  P03 P03_c01.jpg scan_box=289,145,371,199 size=700x461
2026-12-02 12:39:57 UTC  CROP  P04 P04_c01.jpg scan_box=238,198,395,274 size=700x339
2026-12-02 12:39:58 UTC  CROP  P06 P06_c01.jpg scan_box=1209,477,1336,557 size=700x441
2026-12-02 12:39:58 UTC  CROP  P07 P07_c01.jpg scan_box=883,706,994,790 size=700x530
2026-12-02 12:39:59 UTC  CROP  P08 P08_c01.jpg scan_box=533,1997,941,2150 size=700x262
2026-12-02 12:39:59 UTC  CROP  P08 P08_c02.jpg scan_box=5,1978,634,2141 size=700x181
2026-12-02 12:40:00 UTC  CROP  P09 P09_c01.jpg scan_box=506,1835,1166,2032 size=700x209 on=G02
2026-12-02 12:40:01 UTC  CROP  P09 P09_c02.jpg scan_box=973,1986,1440,2135 size=700x223 on=G02
2026-12-02 12:42:00 UTC  READINGS  places=7 letters=13 seen_sha256=4d77a04efaeb012290c7783d34191f1c47e9769c5ae7be995c38bcbd2f36e407
2026-12-02 12:44:14 UTC  CROP  P02 P02_c02.jpg scan_box=1427,92,1539,151 size=700x369
2026-12-02 12:47:03 UTC  APPLY  places=7 changed=4 page_sha256=3a54dc838d22616e12ac3990876c9c92840e9b9a6c307b244d9eee233a634bf7 answers_sha256=626621f84e9cf0a5457ef9276f6f9258e0f83e11dc60bd5e831b62d2b5f76671 unknown_commands=0
2026-12-02 12:47:03 UTC  DONE  all conditions hold
2026-12-02 13:10:08 UTC  DONE  all conditions hold
```
