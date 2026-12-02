# How the run worked: Q87_02_87_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_02_87_011

Page: cote 87, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:12 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=19
2026-12-02 13:01:37 UTC  CROP  P03 P03_c01.jpg scan_box=1067,475,1301,555 size=700x239
2026-12-02 13:01:37 UTC  CROP  P04 P04_c01.jpg scan_box=1349,497,1600,585 size=700x245
2026-12-02 13:01:38 UTC  CROP  P05 P05_c01.jpg scan_box=875,846,1101,938 size=700x285
2026-12-02 13:01:38 UTC  CROP  P06 P06_c01.jpg scan_box=461,955,588,1049 size=700x518
2026-12-02 13:01:38 UTC  CROP  P08 P08_c01.jpg scan_box=887,942,1122,1034 size=700x274
2026-12-02 13:01:38 UTC  CROP  P09 P09_c01.jpg scan_box=231,1292,302,1358 size=700x651
2026-12-02 13:01:39 UTC  CROP  P15 P15_c01.jpg scan_box=985,1991,1105,2069 size=700x455
2026-12-02 13:01:39 UTC  CROP  P16 P16_c01.jpg scan_box=471,2188,716,2263 size=700x214
2026-12-02 13:01:39 UTC  CROP  P17 P17_c01.jpg scan_box=1147,2198,1451,2287 size=700x205
2026-12-02 13:01:39 UTC  CROP  P18 P18_c01.jpg scan_box=473,2263,573,2339 size=700x532
2026-12-02 13:01:39 UTC  CROP  P19 P19_c01.jpg scan_box=1068,2265,1284,2341 size=700x246
2026-12-02 13:01:40 UTC  CROP  P19 P19_c02.jpg scan_box=1296,2267,1470,2343 size=700x306
2026-12-02 13:01:40 UTC  CROP  P20 P20_c01.jpg scan_box=34,1950,228,2136 size=700x671 on=G04
2026-12-02 13:03:44 UTC  CROP  P15 P15_c02.jpg scan_box=1053,2008,1192,2079 size=700x358
2026-12-02 13:11:39 UTC  READINGS  places=15 letters=29 seen_sha256=dbac950b85e5162896c0da30669d4cbfdccbb591b6e2e4d6232b21a53442e523
2026-12-02 13:14:40 UTC  CROP  P05 P05_c02.jpg scan_box=1127,855,1411,953 size=700x242
2026-12-02 13:16:34 UTC  APPLY  places=15 changed=8 page_sha256=4c372475efbd62ee0d429d4f6cf6c897fee0d43faef76c0663e45adeaa2cc793 answers_sha256=00ee62880fff890febd51115065ff4f93ef9e1560d386bbe190503bffdf59740 unknown_commands=0
2026-12-02 13:16:34 UTC  DONE  all conditions hold
2026-12-02 13:30:29 UTC  DONE  all conditions hold
```
