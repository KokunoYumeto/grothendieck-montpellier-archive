# How the run worked: Q10s_07_10_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_07_10_102

Page: cote 10, scan 102. Written by tools/done.py from out/progress.log, 2026-12-02 16:25:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:38 UTC  PLACES  places=6 pictures=6 his=1 placed_by_map=21
2026-12-02 16:04:45 UTC  CROP  P07 P07_c01.jpg scan_box=1599,761,1680,817 size=700x484
2026-12-02 16:04:45 UTC  CROP  P09 P09_c01.jpg scan_box=549,968,649,1018 size=700x350
2026-12-02 16:04:45 UTC  CROP  P10 P10_c01.jpg scan_box=1106,969,1230,1023 size=700x305
2026-12-02 16:04:45 UTC  CROP  P14 P14_c01.jpg scan_box=558,1174,646,1244 size=700x557
2026-12-02 16:04:45 UTC  CROP  P16 P16_c01.jpg scan_box=817,1600,961,1659 size=700x287
2026-12-02 16:04:46 UTC  CROP  P18 P18_c01.jpg scan_box=207,1814,266,1873 size=700x700
2026-12-02 16:22:45 UTC  CROP  P18 P18_c02.jpg scan_box=504,1819,561,1870 size=700x626 on=G05
2026-12-02 16:22:45 UTC  CROP  X01 X01_c01.jpg scan_box=1068,885,1265,954 size=700x245 on=G03
2026-12-02 16:23:03 UTC  READINGS  places=6 letters=7 seen_sha256=34e57a4df735327b8b998f3638b76fb331cb8d9d4c003800c08af716ae76e885
2026-12-02 16:25:57 UTC  APPLY  places=6 changed=6 page_sha256=a63cb1109d29348d50716d8fd315d79f568beed76f0cdf61ccc3bcb84fc041fe answers_sha256=df5bebd5f269af19a8bb1347dcaba83638efb82ac792da653e56fcdeccaa29f5 unknown_commands=0
2026-12-02 16:25:57 UTC  DONE  all conditions hold
2026-12-02 16:25:58 UTC  DONE  all conditions hold
```
