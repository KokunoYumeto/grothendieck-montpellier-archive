# How the run worked: Q80_10_80_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_10_80_061

Page: cote 80, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 13:38:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:23 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=14
2026-12-02 13:00:42 UTC  CROP  P02 P02_c01.jpg scan_box=852,682,1009,786 size=700x464 on=G02
2026-12-02 13:00:42 UTC  CROP  P04 P04_c01.jpg scan_box=670,798,951,879 size=700x202 on=G02
2026-12-02 13:00:42 UTC  CROP  P05 P05_c01.jpg scan_box=984,789,1418,862 size=700x118 on=G02
2026-12-02 13:00:43 UTC  CROP  P06 P06_c01.jpg scan_box=863,980,965,1027 size=700x323 on=G02
2026-12-02 13:00:43 UTC  CROP  P07 P07_c01.jpg scan_box=191,1199,260,1239 size=700x406 on=G03
2026-12-02 13:00:43 UTC  CROP  P08 P08_c01.jpg scan_box=1286,1442,1506,1507 size=700x207 on=G04
2026-12-02 13:00:43 UTC  CROP  P15 P15_c01.jpg scan_box=15,402,124,756 size=216x700 on=page.jpg
2026-12-02 13:00:44 UTC  CROP  P15 P15_c02.jpg scan_box=15,147,128,414 size=296x700 on=page.jpg
2026-12-02 13:01:45 UTC  CROP  P07 P07_c02.jpg scan_box=186,1205,260,1255 size=700x473 on=G03
2026-12-02 13:01:45 UTC  CROP  P09 P09_c01.jpg scan_box=481,1803,865,1893 size=700x164 on=G05
2026-12-02 13:02:34 UTC  READINGS  places=9 letters=18 seen_sha256=d33dec97692a25c109f57e5c4bea70181a7d606edfdeb23a4f6632970534d0a0
2026-12-02 13:03:36 UTC  CROP  P15 P15_c03.jpg scan_box=11,15,144,211 size=475x700 on=page.jpg
2026-12-02 13:03:37 UTC  CROP  P13 P13_c01.jpg scan_box=385,1974,648,2067 size=700x248 on=G05
2026-12-02 13:06:04 UTC  APPLY  places=9 changed=4 page_sha256=e81553ca7143f558c671443ff4a0958c292315d19ede684fe6089cfd06906f78 answers_sha256=d1564f241e53772b80a77943a19b02dcf7dd1f70c4437e73cd3f8cac93c1157b unknown_commands=0
2026-12-02 13:06:04 UTC  DONE  all conditions hold
2026-12-02 13:38:08 UTC  DONE  all conditions hold
```
