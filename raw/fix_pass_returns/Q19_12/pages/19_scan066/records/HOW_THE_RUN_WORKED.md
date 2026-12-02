# How the run worked: Q19_12_19_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_12_19_066

Page: cote 19, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P03 (none (G01 x1.00)).

## The log

```
2026-12-02 12:48:33 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=11
2026-12-02 12:49:36 UTC  CROP  P01 P01_c01.jpg scan_box=1463,27,1688,109 size=700x255
2026-12-02 12:49:36 UTC  CROP  P02 P02_c01.jpg scan_box=1118,175,1665,336 size=700x206
2026-12-02 12:49:37 UTC  CROP  P02 P02_c02.jpg scan_box=419,315,835,457 size=700x239
2026-12-02 12:49:37 UTC  CROP  P05 P05_c01.jpg scan_box=1040,426,1326,492 size=700x162
2026-12-02 12:49:37 UTC  CROP  P07 P07_c01.jpg scan_box=558,538,944,914 size=700x682 on=page.jpg
2026-12-02 12:49:37 UTC  CROP  P07 P07_c02.jpg scan_box=928,527,1290,730 size=700x393 on=page.jpg
2026-12-02 12:49:38 UTC  CROP  P07 P07_c03.jpg scan_box=889,669,1172,759 size=700x223 on=page.jpg
2026-12-02 12:49:38 UTC  CROP  P10 P10_c01.jpg scan_box=1035,798,1361,882 size=700x180 on=page.jpg
2026-12-02 12:49:38 UTC  CROP  P11 P11_c01.jpg scan_box=1151,853,1479,924 size=700x152 on=page.jpg
2026-12-02 12:51:23 UTC  CROP  P11 P11_c02.jpg scan_box=1264,847,1532,929 size=700x214 on=page.jpg
2026-12-02 12:52:01 UTC  READINGS  places=7 letters=13 seen_sha256=1b39593e4e1f8ee677e7acfef43339620ba8506141bbe543d7b91977716132df
2026-12-02 12:54:19 UTC  CROP  P08 P08_c01.jpg scan_box=1054,753,1146,830 size=700x586 on=page.jpg
2026-12-02 12:54:19 UTC  CROP  P09 P09_c01.jpg scan_box=1361,748,1466,822 size=700x493 on=page.jpg
2026-12-02 12:55:42 UTC  APPLY  places=7 changed=4 page_sha256=8d2dc1c02f2347f7c798bd5e9f97dae54856ff21c503c95ec74c11eed72c6a22 answers_sha256=940739bbc0d3457d2a4b098f489c1fff63600be3982881d8575c7287451296ed unknown_commands=0
2026-12-02 12:55:42 UTC  DONE  all conditions hold
2026-12-02 13:27:20 UTC  DONE  all conditions hold
```
