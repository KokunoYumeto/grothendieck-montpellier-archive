# How the run worked: Q10s_07_10_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_07_10_089

Page: cote 10, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:54:30 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=17
2026-12-02 15:55:15 UTC  CROP  P02 P02_c01.jpg scan_box=1032,528,1127,584 size=700x413
2026-12-02 15:55:15 UTC  CROP  P05 P05_c01.jpg scan_box=985,1027,1235,1086 size=700x165
2026-12-02 15:55:16 UTC  CROP  P09 P09_c01.jpg scan_box=1200,1257,1355,1333 size=700x343
2026-12-02 15:55:16 UTC  CROP  P13 P13_c01.jpg scan_box=224,1829,293,1899 size=690x700
2026-12-02 15:55:16 UTC  CROP  P17 P17_c01.jpg scan_box=1361,2001,1661,2096 size=700x222
2026-12-02 15:55:16 UTC  CROP  P19 P19_c01.jpg scan_box=22,1928,1663,2130 size=700x86
2026-12-02 15:56:12 UTC  CROP  P19 P19_c02.jpg scan_box=122,114,645,351 size=700x317 on=page.jpg
2026-12-02 15:56:12 UTC  READINGS  places=6 letters=8 seen_sha256=0db8c69081f315dc980d7009b101562e882d881c99ae1f3701836a9865d5a75e
2026-12-02 15:57:22 UTC  APPLY  places=6 changed=2 page_sha256=bccf0babd563b4f5166a4890dd2435372b2e9d8fbbd408962e972dec748341f1 answers_sha256=84b2006c11280976c8217df634325f6ac5939631de722b0427b890e7140aaf0e unknown_commands=0
2026-12-02 15:57:22 UTC  DONE  all conditions hold
```
