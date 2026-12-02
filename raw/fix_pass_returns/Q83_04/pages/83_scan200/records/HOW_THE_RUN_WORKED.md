# How the run worked: Q83_04_83_200

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_04_83_200

Page: cote 83, scan 200. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:27 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=8
2026-12-02 13:05:32 UTC  CROP  P01 P01_c01.jpg scan_box=268,19,828,231 size=700x265
2026-12-02 13:05:32 UTC  CROP  P01 P01_c02.jpg scan_box=253,286,715,482 size=700x297 on=G02
2026-12-02 13:05:32 UTC  CROP  P02 P02_c01.jpg scan_box=128,921,814,1050 size=700x132 on=G04
2026-12-02 13:05:32 UTC  CROP  P04 P04_c01.jpg scan_box=2084,437,2193,563 size=606x700
2026-12-02 13:05:33 UTC  CROP  P05 P05_c01.jpg scan_box=2111,1171,2208,1634 size=147x700 on=page.jpg
2026-12-02 13:05:33 UTC  CROP  P06 P06_c01.jpg scan_box=2048,195,2140,650 size=142x700 on=page.jpg
2026-12-02 13:05:33 UTC  CROP  P07 P07_c01.jpg scan_box=2019,854,2080,1072 size=196x700
2026-12-02 13:05:34 UTC  CROP  P08 P08_c01.jpg scan_box=1904,199,1980,618 size=127x700 on=page.jpg
2026-12-02 13:06:12 UTC  READINGS  places=7 letters=14 seen_sha256=ae5dee78db10eac4c6232fc66982261429c83cf38da05c3b664cae4b443fd4e8
2026-12-02 13:07:09 UTC  APPLY  places=7 changed=2 page_sha256=ac83cf42aeecad04a0bc82fe4e16ecc446c58f2590f22d8b1cf04ad422b5b164 answers_sha256=da00fb160fd0b248eb73f6e4d30499cc26fe07dae39a47214468d87e03b2b498 unknown_commands=0
2026-12-02 13:07:10 UTC  DONE  all conditions hold
2026-12-02 13:26:17 UTC  DONE  all conditions hold
```
