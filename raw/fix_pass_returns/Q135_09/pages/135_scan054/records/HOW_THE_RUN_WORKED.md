# How the run worked: Q135_09_135_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_09_135_054

Page: cote 135, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:15 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=22
2026-12-02 13:02:09 UTC  CROP  P03 P03_c01.jpg scan_box=324,250,548,419 size=700x528
2026-12-02 13:02:09 UTC  CROP  P03 P03_c02.jpg scan_box=746,324,1080,444 size=700x251
2026-12-02 13:02:09 UTC  CROP  P04 P04_c01.jpg scan_box=182,432,265,503 size=700x599
2026-12-02 13:02:09 UTC  CROP  P09 P09_c01.jpg scan_box=1540,511,1685,596 size=700x410
2026-12-02 13:02:10 UTC  CROP  P14 P14_c01.jpg scan_box=1299,941,1397,1032 size=700x650
2026-12-02 13:02:10 UTC  CROP  P16 P16_c01.jpg scan_box=1297,1785,1436,1852 size=700x337 on=G06
2026-12-02 13:02:10 UTC  CROP  P16 P16_c02.jpg scan_box=1454,1244,1685,1334 size=700x273
2026-12-02 13:02:10 UTC  CROP  P16 P16_c03.jpg scan_box=1412,1514,1572,1580 size=700x289
2026-12-02 13:02:10 UTC  CROP  P19 P19_c01.jpg scan_box=314,2027,379,2090 size=700x678
2026-12-02 13:02:11 UTC  CROP  P10 P10_c01.jpg scan_box=1080,676,1156,745 size=700x636 on=G02
2026-12-02 13:02:41 UTC  READINGS  places=6 letters=11 seen_sha256=b2cd77abfb3f37ef31ebe8c312a82a847ee9b9f8447d8ba96ed41d9e83f3652c
2026-12-02 13:04:00 UTC  APPLY  places=6 changed=4 page_sha256=f016198473428a452ea9758f20daa8416c9532a32d37fd5b8d313af84b9c5b66 answers_sha256=e2d92d0d85c626d927177e4709e70ca73c3fb91e83bc44ee56360d61164326ed unknown_commands=0
2026-12-02 13:04:00 UTC  DONE  all conditions hold
2026-12-02 13:23:02 UTC  DONE  all conditions hold
```
