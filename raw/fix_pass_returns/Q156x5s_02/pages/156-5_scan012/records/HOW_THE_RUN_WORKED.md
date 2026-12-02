# How the run worked: Q156x5s_02_156-5_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_02_156-5_012

Page: cote 156-5, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:57 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=23
2026-12-02 15:51:53 UTC  CROP  P01 P01_c01.jpg scan_box=1144,79,1249,175 size=700x640
2026-12-02 15:51:54 UTC  CROP  P02 P02_c01.jpg scan_box=811,208,936,276 size=700x381
2026-12-02 15:51:54 UTC  CROP  P03 P03_c01.jpg scan_box=808,596,915,709 size=663x700
2026-12-02 15:51:54 UTC  CROP  P04 P04_c01.jpg scan_box=881,803,997,907 size=700x628
2026-12-02 15:51:54 UTC  CROP  P04 P04_c02.jpg scan_box=1558,805,1673,895 size=700x548
2026-12-02 15:51:54 UTC  CROP  P06 P06_c01.jpg scan_box=849,1181,1110,1255 size=700x198
2026-12-02 15:51:54 UTC  CROP  P07 P07_c01.jpg scan_box=1236,1161,1336,1255 size=700x658
2026-12-02 15:51:55 UTC  CROP  P11 P11_c01.jpg scan_box=594,1300,700,1390 size=700x594
2026-12-02 15:51:55 UTC  CROP  P16 P16_c01.jpg scan_box=832,1703,1009,1809 size=700x419
2026-12-02 15:51:55 UTC  CROP  P17 P17_c01.jpg scan_box=372,1830,599,1934 size=700x321
2026-12-02 15:51:55 UTC  CROP  P20 P20_c01.jpg scan_box=868,1952,1257,2052 size=700x180
2026-12-02 15:53:13 UTC  READINGS  places=10 letters=12 seen_sha256=22cc9a1837b86ce73f83e30939e763724e4078524da9317cbd04060c9ce2b505
2026-12-02 15:53:59 UTC  CROP  P04 P04_c03.jpg scan_box=1255,804,1387,892 size=700x467
2026-12-02 15:55:47 UTC  APPLY  places=10 changed=9 page_sha256=8c090f40a17877dc7dde2dc1876b4179c17b16982c5eecedd2852007b08379b7 answers_sha256=76d71e252e80a94108b0eeba53fc9b29ddb8a636af97288dbe913a90107ca924 unknown_commands=0
2026-12-02 15:55:47 UTC  DONE  all conditions hold
```
