# How the run worked: Q12s_06_12_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_06_12_087

Page: cote 12, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:31 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=20
2026-12-02 15:41:30 UTC  CROP  P01 P01_c01.jpg scan_box=948,68,1051,147 size=700x537
2026-12-02 15:41:31 UTC  CROP  P03 P03_c01.jpg scan_box=582,938,737,1056 size=700x533
2026-12-02 15:41:31 UTC  CROP  P03 P03_c02.jpg scan_box=1139,937,1309,1037 size=700x412
2026-12-02 15:41:31 UTC  CROP  P04 P04_c01.jpg scan_box=1319,1093,1468,1199 size=700x498
2026-12-02 15:41:31 UTC  CROP  P05 P05_c01.jpg scan_box=809,1288,1194,1410 size=700x222
2026-12-02 15:41:31 UTC  CROP  P10 P10_c01.jpg scan_box=555,1732,687,1788 size=700x297 on=G04
2026-12-02 15:41:31 UTC  CROP  P15 P15_c01.jpg scan_box=388,1889,668,1973 size=700x210
2026-12-02 15:41:32 UTC  CROP  P16 P16_c01.jpg scan_box=1296,1852,1459,1915 size=700x271
2026-12-02 15:41:32 UTC  CROP  P19 P19_c01.jpg scan_box=1151,2031,1516,2101 size=700x134
2026-12-02 15:41:32 UTC  CROP  P20 P20_c01.jpg scan_box=1338,2074,1641,2131 size=700x132
2026-12-02 15:42:59 UTC  READINGS  places=9 letters=10 seen_sha256=b70f6c31e75c906dbd2d9ca865cb8a05659b7a5600d607d151cd2495f70d302a
2026-12-02 15:44:13 UTC  CROP  X01 X01_c01.jpg scan_box=1101,290,1201,354 size=700x448 on=G01
2026-12-02 15:45:37 UTC  APPLY  places=9 changed=6 page_sha256=eb898517b5b828fca9c6910b2b856db52e9edba8d6c58bd70a3b8d28eafb8d14 answers_sha256=25ff73ee41fd411eeb1780caf257a4b3f7a66f9b58f7aeb282970d7396dd222b unknown_commands=0
2026-12-02 15:45:37 UTC  DONE  all conditions hold
```
