# How the run worked: Q133_01_133_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_01_133_003

Page: cote 133, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:52 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=6
2026-12-02 12:59:10 UTC  CROP  P01 P01_c01.jpg scan_box=740,43,1018,122 size=700x199
2026-12-02 12:59:10 UTC  CROP  P01 P01_c02.jpg scan_box=1179,55,1432,131 size=700x210
2026-12-02 12:59:11 UTC  CROP  P02 P02_c01.jpg scan_box=887,195,1199,396 size=700x451 on=page.jpg
2026-12-02 12:59:11 UTC  CROP  P03 P03_c01.jpg scan_box=273,373,592,447 size=700x162
2026-12-02 12:59:11 UTC  CROP  P04 P04_c01.jpg scan_box=687,558,941,726 size=700x463
2026-12-02 12:59:12 UTC  CROP  P05 P05_c01.jpg scan_box=323,757,994,870 size=700x118
2026-12-02 12:59:12 UTC  CROP  P05 P05_c02.jpg scan_box=985,704,1446,840 size=700x207
2026-12-02 12:59:12 UTC  CROP  P06 P06_c01.jpg scan_box=401,944,754,1039 size=700x188
2026-12-02 12:59:13 UTC  CROP  P07 P07_c01.jpg scan_box=1106,1007,1181,1182 size=300x700
2026-12-02 13:00:35 UTC  READINGS  places=7 letters=13 seen_sha256=d1d6ae7b8e3c92d31d723bfdbee419222cde24d6686ecf0c7e7d6acdf7d28f15
2026-12-02 13:01:48 UTC  CROP  P02 P02_c02.jpg scan_box=1424,288,1638,368 size=700x262
2026-12-02 13:02:52 UTC  CROP  X01 X01_c01.jpg scan_box=491,1206,891,1363 size=700x275 on=page.jpg
2026-12-02 13:05:09 UTC  APPLY  places=7 changed=5 page_sha256=7d2e688c8451024b502721b94f35069f01d0e17557d67089878c6ec6aa0e8f35 answers_sha256=358b365bfc9fbff026765861145abec00a46e5051bb611894e88a0a5b68837fc unknown_commands=0
2026-12-02 13:05:09 UTC  DONE  all conditions hold
2026-12-02 13:34:34 UTC  DONE  all conditions hold
```
