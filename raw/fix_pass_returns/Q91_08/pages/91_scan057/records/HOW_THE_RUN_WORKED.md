# How the run worked: Q91_08_91_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_08_91_057

Page: cote 91, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:13 UTC.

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
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:19 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=8
2026-12-02 11:44:13 UTC  CROP  P01 P01_c01.jpg scan_box=617,252,923,371 size=700x272
2026-12-02 11:44:13 UTC  CROP  P01 P01_c02.jpg scan_box=1330,379,1448,495 size=700x688
2026-12-02 11:44:13 UTC  CROP  P01 P01_c03.jpg scan_box=1054,786,1236,879 size=700x358
2026-12-02 11:44:13 UTC  CROP  P02 P02_c01.jpg scan_box=959,1023,1056,1079 size=700x404
2026-12-02 11:44:14 UTC  CROP  P05 P05_c01.jpg scan_box=1418,1093,1641,1184 size=700x286
2026-12-02 11:44:14 UTC  CROP  P07 P07_c01.jpg scan_box=786,1708,1154,1825 size=700x223
2026-12-02 11:44:14 UTC  CROP  P08 P08_c01.jpg scan_box=1057,1976,1660,2076 size=700x116
2026-12-02 11:44:14 UTC  CROP  P09 P09_c01.jpg scan_box=19,1610,503,2046 size=700x631 on=page.jpg
2026-12-02 11:44:53 UTC  CROP  P01 P01_c04.jpg scan_box=327,174,988,273 size=700x105
2026-12-02 11:45:23 UTC  READINGS  places=7 letters=14 seen_sha256=7c0cb8a02c8da73fa211862adb34c54b86ec36b888023c7c7155fd0b93f951d1
2026-12-02 11:47:29 UTC  CROP  X01 X01_c01.jpg scan_box=663,1813,1007,1921 size=700x220 on=G03
2026-12-02 11:48:37 UTC  APPLY  places=7 changed=5 page_sha256=c2e0fd2ca51169e4c2b6c30a74e518fb520d68392689a194ba43bc2336f99613 answers_sha256=d407bc193b50d30f4591a5eb51d1610d0ca14f84bdb162d47ad35035390c26c3 unknown_commands=0
2026-12-02 11:48:37 UTC  DONE  all conditions hold
2026-12-02 12:14:56 UTC  DONE  all conditions hold
2026-12-02 12:16:13 UTC  DONE  all conditions hold
```
