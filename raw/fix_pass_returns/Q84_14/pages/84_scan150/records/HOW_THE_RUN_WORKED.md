# How the run worked: Q84_14_84_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_14_84_150

Page: cote 84, scan 150. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:51 UTC  PLACES  places=13 pictures=2 his=0 placed_by_map=11
2026-12-02 11:55:52 UTC  CROP  P01 P01_c01.jpg scan_box=178,36,969,199 size=700x144
2026-12-02 11:55:52 UTC  CROP  P01 P01_c02.jpg scan_box=1102,39,1929,178 size=700x118
2026-12-02 11:55:53 UTC  CROP  P02 P02_c01.jpg scan_box=400,213,690,387 size=700x420
2026-12-02 11:55:53 UTC  CROP  P03 P03_c01.jpg scan_box=933,217,1397,324 size=700x161
2026-12-02 11:55:53 UTC  CROP  P04 P04_c01.jpg scan_box=1178,296,1398,337 size=700x130
2026-12-02 11:55:53 UTC  CROP  P05 P05_c01.jpg scan_box=1141,301,1867,426 size=700x121
2026-12-02 11:55:53 UTC  CROP  P06 P06_c01.jpg scan_box=238,491,767,633 size=700x188
2026-12-02 11:55:54 UTC  CROP  P06 P06_c02.jpg scan_box=808,500,1331,771 size=700x363
2026-12-02 11:55:54 UTC  CROP  P07 P07_c01.jpg scan_box=290,840,567,949 size=700x275
2026-12-02 11:55:54 UTC  CROP  P08 P08_c01.jpg scan_box=305,832,572,946 size=700x299
2026-12-02 11:55:54 UTC  CROP  P09 P09_c01.jpg scan_box=588,827,761,921 size=700x380
2026-12-02 11:55:55 UTC  CROP  P11 P11_c01.jpg scan_box=1227,750,1873,878 size=700x139
2026-12-02 11:55:55 UTC  CROP  P12 P12_c01.jpg scan_box=1716,888,2136,1129 size=700x402 on=page.jpg
2026-12-02 11:55:55 UTC  CROP  P13 P13_c01.jpg scan_box=203,1036,479,1115 size=700x200
2026-12-02 11:55:55 UTC  CROP  P13 P13_c02.jpg scan_box=702,1001,1176,1087 size=700x127
2026-12-02 11:55:55 UTC  CROP  P15 P15_c01.jpg scan_box=522,1214,983,1324 size=700x167
2026-12-02 11:55:55 UTC  CROP  P15 P15_c02.jpg scan_box=976,1183,1352,1268 size=700x158
2026-12-02 11:57:08 UTC  READINGS  places=13 letters=25 seen_sha256=71a3e138301b56b603e93131f779c62a1da09dc7b02517e0bbd80dfcf7eff21e
2026-12-02 12:00:32 UTC  APPLY  places=13 changed=9 page_sha256=d5acfe8dd49795dd29db489b93e01841281dfa043b0007d0ade9c47392d070e9 answers_sha256=9cf5dfc594dfc56e601e4edcaa6bed5e602e69ef34fab85d8694374b9e787270 unknown_commands=0
2026-12-02 12:00:33 UTC  DONE  all conditions hold
2026-12-02 12:23:31 UTC  DONE  all conditions hold
```
