# How the run worked: Q23_14_23_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_14_23_098

Page: cote 23, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 5 |

| decided by | places |
|---|---|
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:00 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=15
2026-12-02 12:31:19 UTC  CROP  P02 P02_c01.jpg scan_box=1151,56,1654,211 size=700x216
2026-12-02 12:31:20 UTC  CROP  P11 P11_c01.jpg scan_box=890,1018,1205,1141 size=700x273
2026-12-02 12:31:20 UTC  CROP  P13 P13_c01.jpg scan_box=422,1718,791,1828 size=700x209
2026-12-02 12:31:21 UTC  CROP  P14 P14_c01.jpg scan_box=1281,1680,1620,1826 size=700x301 on=page.jpg
2026-12-02 12:31:21 UTC  CROP  P15 P15_c01.jpg scan_box=281,2061,404,2128 size=700x381
2026-12-02 12:31:48 UTC  CROP  P12 P12_c01.jpg scan_box=1078,1284,1578,1437 size=700x214 on=page.jpg
2026-12-02 12:32:12 UTC  READINGS  places=5 letters=10 seen_sha256=5dc00abcb135ce64fab55bd298e7a37f07fcf3a357746675331957c33403b184
2026-12-02 12:32:57 UTC  APPLY  places=5 changed=0 page_sha256=90c6c1bcc9f33972c54f59610ee6d078f139eb9a51ae6b5de63f2b818d34d3fa answers_sha256=a44758c3493bcf6cd9ec366f304f7974a59720673a59d3ded512978efee371d7 unknown_commands=0
2026-12-02 12:32:57 UTC  DONE  all conditions hold
2026-12-02 12:35:55 UTC  DONE  all conditions hold
2026-12-02 13:11:17 UTC  DONE  all conditions hold
```
