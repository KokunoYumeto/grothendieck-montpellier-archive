# How the run worked: Q67_03_67_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_03_67_020

Page: cote 67, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:17:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:28 UTC  PLACES  places=7 pictures=8 his=0 placed_by_map=39
2026-12-02 13:00:56 UTC  CROP  P06 P06_c01.jpg scan_box=1562,218,1673,266 size=700x303
2026-12-02 13:00:57 UTC  CROP  P08 P08_c01.jpg scan_box=592,292,645,335 size=700x568
2026-12-02 13:00:57 UTC  CROP  P11 P11_c01.jpg scan_box=1066,448,1193,502 size=700x298
2026-12-02 13:00:58 UTC  CROP  P18 P18_c01.jpg scan_box=465,882,623,939 size=700x253
2026-12-02 13:00:59 UTC  CROP  P26 P26_c01.jpg scan_box=652,1365,777,1411 size=700x258
2026-12-02 13:00:59 UTC  CROP  P31 P31_c01.jpg scan_box=458,1625,545,1674 size=700x394
2026-12-02 13:01:00 UTC  CROP  P39 P39_c01.jpg scan_box=1037,2103,1109,2156 size=700x515
2026-12-02 13:07:55 UTC  READINGS  places=7 letters=12 seen_sha256=383dfa1c241d2beaa5a3c1e6dfa237489c65bd528b555475f8ac7655a062bfd8
2026-12-02 13:08:49 UTC  CROP  X01 X01_c01.jpg scan_box=853,1365,1033,1416 size=700x198 on=G05
2026-12-02 13:09:23 UTC  CROP  X02 X02_c01.jpg scan_box=535,2060,747,2102 size=700x139 on=G08
2026-12-02 13:11:37 UTC  APPLY  places=7 changed=7 page_sha256=ba7d5246b8e7e231f7b2d3bc900efecf5e658c130c5a94f84ac86673d5a2947b answers_sha256=0817d4dcf35c46db258505815c4328c2c55fd1c957601b196edb87ab349b141a unknown_commands=0
2026-12-02 13:11:37 UTC  DONE  all conditions hold
2026-12-02 13:17:40 UTC  DONE  all conditions hold
```
