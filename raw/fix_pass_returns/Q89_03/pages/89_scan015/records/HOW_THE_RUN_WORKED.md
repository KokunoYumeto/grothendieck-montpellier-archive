# How the run worked: Q89_03_89_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_03_89_015

Page: cote 89, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:06 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-02 12:27:18 UTC  CROP  P01 P01_c01.jpg scan_box=293,38,417,139 size=700x570
2026-12-02 12:27:18 UTC  CROP  P02 P02_c01.jpg scan_box=714,139,977,271 size=700x351
2026-12-02 12:27:18 UTC  CROP  P02 P02_c02.jpg scan_box=1105,136,1632,273 size=700x182
2026-12-02 12:27:19 UTC  CROP  P03 P03_c01.jpg scan_box=888,411,1069,509 size=700x379
2026-12-02 12:27:19 UTC  CROP  P04 P04_c01.jpg scan_box=280,540,588,649 size=700x248
2026-12-02 12:27:19 UTC  CROP  P05 P05_c01.jpg scan_box=461,542,707,642 size=700x285
2026-12-02 12:27:19 UTC  CROP  P06 P06_c01.jpg scan_box=873,523,1079,624 size=700x343
2026-12-02 12:27:20 UTC  CROP  P08 P08_c01.jpg scan_box=856,644,1060,746 size=700x350
2026-12-02 12:27:20 UTC  CROP  P11 P11_c01.jpg scan_box=737,1084,851,1194 size=700x675
2026-12-02 12:27:20 UTC  CROP  P12 P12_c01.jpg scan_box=590,1391,781,1557 size=700x608
2026-12-02 12:27:20 UTC  CROP  P12 P12_c02.jpg scan_box=775,1328,922,1461 size=700x633
2026-12-02 12:27:20 UTC  CROP  P13 P13_c01.jpg scan_box=528,1717,736,1809 size=700x310
2026-12-02 12:27:21 UTC  CROP  P13 P13_c02.jpg scan_box=1098,1673,1393,1890 size=700x515
2026-12-02 12:27:21 UTC  CROP  P14 P14_c01.jpg scan_box=451,1892,537,1955 size=700x513
2026-12-02 12:29:43 UTC  CROP  P07 P07_c01.jpg scan_box=1228,525,1351,614 size=700x507
2026-12-02 12:30:33 UTC  READINGS  places=11 letters=22 seen_sha256=bdbdab3a201a2a9014cbac4e06a8e2b82b65c16966fd6556a5db1ee136332a7e
2026-12-02 12:32:07 UTC  CROP-REFUSED  P08 used=15 cap=14
2026-12-02 12:33:12 UTC  APPLY  places=11 changed=6 page_sha256=093be2e77a6c0d58f671d594e8a1ca5054c5636afd66f77aa65099f74262042d answers_sha256=1eda08ad1f50ecdb4988c384d6cfa7cbf09051185ba3cbbcf25111771aecf308 unknown_commands=1
2026-12-02 12:33:12 UTC  DONE  all conditions hold
2026-12-02 12:34:18 UTC  DONE  all conditions hold
2026-12-02 12:52:55 UTC  DONE  all conditions hold
```
