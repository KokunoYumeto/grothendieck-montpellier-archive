# How the run worked: Q161x6_03_161-6_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_03_161-6_016

Page: cote 161-6, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:23:10 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=9
2026-12-02 09:24:00 UTC  CROP  P01 P01_c01.jpg scan_box=438,83,597,182 size=700x436
2026-12-02 09:24:01 UTC  CROP  P02 P02_c01.jpg scan_box=579,12,1041,94 size=700x124
2026-12-02 09:24:01 UTC  CROP  P03 P03_c01.jpg scan_box=300,235,1004,456 size=700x220
2026-12-02 09:24:01 UTC  CROP  P03 P03_c02.jpg scan_box=476,926,1151,1178 size=700x261
2026-12-02 09:24:01 UTC  CROP  P03 P03_c03.jpg scan_box=457,1166,1445,1391 size=700x159
2026-12-02 09:24:01 UTC  CROP  P03 P03_c04.jpg scan_box=803,1458,1684,1644 size=700x148
2026-12-02 09:24:01 UTC  CROP  P04 P04_c01.jpg scan_box=555,1689,830,1802 size=700x288
2026-12-02 09:24:02 UTC  CROP  P06 P06_c01.jpg scan_box=428,1845,675,1918 size=700x207
2026-12-02 09:24:02 UTC  CROP  P07 P07_c01.jpg scan_box=385,1928,696,2004 size=700x171
2026-12-02 09:24:02 UTC  CROP  P08 P08_c01.jpg scan_box=568,1953,1106,2040 size=700x113
2026-12-02 09:24:02 UTC  CROP  P09 P09_c01.jpg scan_box=834,2024,1627,2105 size=700x72
2026-12-02 09:24:02 UTC  CROP  P12 P12_c01.jpg scan_box=846,2172,1491,2213 size=700x44 on=G03
2026-12-02 09:25:01 UTC  READINGS  places=9 letters=18 seen_sha256=1f27364530175f0ce5a90e8788e3ad7a10270051e8559d1c273b2940b3eec35d
2026-12-02 09:26:57 UTC  APPLY  places=9 changed=3 page_sha256=7f64af03963d0eacdc6149dc69fac6e34c29fcfdc44a50c6bc39c0b044ff3176 answers_sha256=29a8a176b0b2e354ec08b86430fd8ee2bbcdbd66032d3c4f2b5d283c3ec73c6f unknown_commands=1
2026-12-02 09:26:57 UTC  DONE  all conditions hold
2026-12-02 09:27:29 UTC  APPLY  places=9 changed=3 page_sha256=207d755036dc455efa37cf3593f9f850122877fd6c0def45fb51bf501ab61736 answers_sha256=8f9a89349727bfd43bb8d0017d934f1373a22a7532183098c5ad14a2a3e7c9c1 unknown_commands=0
2026-12-02 09:27:30 UTC  DONE  all conditions hold
2026-12-02 09:47:27 UTC  APPLY  places=9 changed=3 page_sha256=207d755036dc455efa37cf3593f9f850122877fd6c0def45fb51bf501ab61736 answers_sha256=8f9a89349727bfd43bb8d0017d934f1373a22a7532183098c5ad14a2a3e7c9c1 unknown_commands=0
2026-12-02 09:47:27 UTC  DONE  all conditions hold
2026-12-02 09:48:37 UTC  DONE  all conditions hold
```
