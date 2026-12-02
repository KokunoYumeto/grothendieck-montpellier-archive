# How the run worked: Q93_14_93_216

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_14_93_216

Page: cote 93, scan 216. Written by tools/done.py from out/progress.log, 2026-12-02 19:45:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:25:09 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=6
2026-12-02 19:28:51 UTC  CROP  P01 P01_c01.jpg scan_box=129,513,236,1069 size=135x700 on=page.jpg
2026-12-02 19:28:52 UTC  CROP  P02 P02_c01.jpg scan_box=236,833,313,1078 size=220x700 on=G03
2026-12-02 19:28:53 UTC  CROP  P03 P03_c01.jpg scan_box=523,937,653,1249 size=292x700 on=G03
2026-12-02 19:28:53 UTC  CROP  P03 P03_c02.jpg scan_box=699,1050,782,1483 size=134x700 on=G04
2026-12-02 19:28:53 UTC  CROP  P04 P04_c01.jpg scan_box=1021,581,1125,1114 size=137x700 on=G03
2026-12-02 19:28:54 UTC  CROP  P05 P05_c01.jpg scan_box=1561,757,1643,1121 size=158x700 on=G03
2026-12-02 19:28:54 UTC  CROP  P06 P06_c01.jpg scan_box=2056,754,2127,946 size=259x700 on=G03
2026-12-02 19:28:54 UTC  CROP  P08 P08_c01.jpg scan_box=553,1402,1127,1674 size=700x332 on=G04
2026-12-02 19:32:12 UTC  READINGS  places=7 letters=14 seen_sha256=6edee190e0b3431a6d1fba95b70c2bd917d193f19d80bd7683937a54c1548adb
2026-12-02 19:35:55 UTC  CROP  P04 P04_c02.jpg scan_box=1128,119,1238,582 size=166x700 on=G02
2026-12-02 19:45:04 UTC  APPLY  places=7 changed=4 page_sha256=7124c9353f8d70a4239577df42828bcdbdde7c1c7ee97e210575edfaf3d76923 answers_sha256=feb41b488a83b6408f4f88425748a67212a0074bf70a5e14ed4babf3304000f7 unknown_commands=0
2026-12-02 19:45:04 UTC  DONE  all conditions hold
2026-12-02 19:45:52 UTC  DONE  all conditions hold
```
