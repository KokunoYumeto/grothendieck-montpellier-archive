# How the run worked: Q158_01_158_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_01_158_002

Page: cote 158, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:29 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=12
2026-12-02 12:57:48 UTC  CROP  P01 P01_c01.jpg scan_box=213,93,322,191 size=700x629
2026-12-02 12:57:49 UTC  CROP  P02 P02_c01.jpg scan_box=228,206,538,363 size=700x355
2026-12-02 12:57:50 UTC  CROP  P02 P02_c02.jpg scan_box=841,198,941,279 size=700x567
2026-12-02 12:57:51 UTC  CROP  P03 P03_c01.jpg scan_box=461,343,942,523 size=700x262
2026-12-02 12:57:52 UTC  CROP  P04 P04_c01.jpg scan_box=1135,562,1263,681 size=700x651
2026-12-02 12:57:53 UTC  CROP  P04 P04_c02.jpg scan_box=1247,567,1394,679 size=700x533
2026-12-02 12:57:53 UTC  CROP  P06 P06_c01.jpg scan_box=248,763,745,1351 size=592x700 on=page.jpg
2026-12-02 12:57:54 UTC  CROP  P06 P06_c02.jpg scan_box=705,1131,908,1238 size=700x369
2026-12-02 12:57:55 UTC  CROP  P07 P07_c01.jpg scan_box=356,1485,759,1684 size=700x346
2026-12-02 12:57:55 UTC  CROP  P08 P08_c01.jpg scan_box=661,1655,979,1730 size=700x165
2026-12-02 12:57:56 UTC  CROP  P09 P09_c01.jpg scan_box=714,1703,791,1775 size=700x655
2026-12-02 12:57:57 UTC  CROP  P10 P10_c01.jpg scan_box=825,1703,969,1786 size=700x403
2026-12-02 12:57:58 UTC  CROP  P11 P11_c01.jpg scan_box=1394,1343,1560,1631 size=403x700
2026-12-02 12:57:58 UTC  CROP  P12 P12_c01.jpg scan_box=386,1924,811,2082 size=700x260
2026-12-02 12:57:59 UTC  CROP  P12 P12_c02.jpg scan_box=1064,2004,1327,2195 size=700x508
2026-12-02 12:58:00 UTC  CROP  P12 P12_c03.jpg scan_box=1346,2004,1683,2183 size=700x372
2026-12-02 12:59:18 UTC  READINGS  places=11 letters=21 seen_sha256=eabf657ac029aed255da9aff57228fa5872e916511852a4d47a5113e13a12e5b
2026-12-02 13:02:14 UTC  APPLY  places=11 changed=5 page_sha256=0e1715e736cf996bbc9bdeda7a361fe7296760d56b0f7a90229a64bc5cf4d6df answers_sha256=7fd623412d586b2124eb5ed9b8e3a053cb45687ca593cb73fb68229057babff6 unknown_commands=0
2026-12-02 13:02:15 UTC  DONE  all conditions hold
2026-12-02 13:34:40 UTC  DONE  all conditions hold
```
