# How the run worked: Q84_18_84_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_18_84_099

Page: cote 84, scan 99. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:18 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=10
2026-12-02 13:00:45 UTC  CROP  P08 P08_c01.jpg scan_box=243,759,641,854 size=700x167 on=G02
2026-12-02 13:00:45 UTC  CROP  P09 P09_c01.jpg scan_box=84,961,700,1226 size=700x301
2026-12-02 13:00:45 UTC  CROP  P09 P09_c02.jpg scan_box=1172,780,1665,1028 size=700x352
2026-12-02 13:00:46 UTC  CROP  P09 P09_c03.jpg scan_box=222,1418,848,1682 size=700x295
2026-12-02 13:00:46 UTC  CROP  P10 P10_c01.jpg scan_box=762,2015,1142,2123 size=700x199
2026-12-02 13:00:46 UTC  CROP  P10 P10_c02.jpg scan_box=1210,1944,1675,2109 size=700x248 on=page.jpg
2026-12-02 13:00:46 UTC  CROP  P10 P10_c03.jpg scan_box=1061,2177,1499,2279 size=700x163
2026-12-02 13:02:20 UTC  READINGS  places=5 letters=10 seen_sha256=286647747b36d397e925cce5335697eb5ba378dc537680119fbf8f2fd586cf61
2026-12-02 13:06:05 UTC  APPLY  places=5 changed=3 page_sha256=14223ac36618aa50979bbeae26b0a3a59aba1a7f600d49b145986aba1e2cc19a answers_sha256=4292814c2f775b6d82dc80f2e944d35e8f00a6b0866c52c161c6a44c9a07e306 unknown_commands=0
2026-12-02 13:06:05 UTC  DONE-NOT-YET  1 missing
2026-12-02 13:06:22 UTC  CROP-REFUSED  P03 used=7 cap=7
2026-12-02 13:07:29 UTC  CROP  X01 X01_c01.jpg scan_box=1502,86,1658,138 size=700x233 on=G01
2026-12-02 13:08:02 UTC  APPLY  places=5 changed=3 page_sha256=b6a9a1f8ffd3ff7782c98e389f3a17c4ca563aeb7a96710ca4339930c07095c0 answers_sha256=dbd8db19a67d9ac7cbde555733b060b9f698c8e12ec54f8e4bf4a5ef106192cc unknown_commands=0
2026-12-02 13:08:02 UTC  DONE  all conditions hold
2026-12-02 13:27:21 UTC  DONE  all conditions hold
```
