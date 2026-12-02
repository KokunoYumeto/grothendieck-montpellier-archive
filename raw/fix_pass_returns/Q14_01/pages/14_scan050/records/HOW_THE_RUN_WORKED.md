# How the run worked: Q14_01_14_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_01_14_050

Page: cote 14, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-02 13:14:34 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-02 13:16:13 UTC  CROP  P02 P02_c01.jpg scan_box=513,222,829,314 size=700x204
2026-12-02 13:16:14 UTC  CROP  P02 P02_c02.jpg scan_box=520,305,849,391 size=700x183
2026-12-02 13:16:14 UTC  CROP  P02 P02_c03.jpg scan_box=847,315,1414,424 size=700x135
2026-12-02 13:16:14 UTC  CROP  P03 P03_c01.jpg scan_box=208,798,581,862 size=700x120
2026-12-02 13:16:14 UTC  CROP  P04 P04_c01.jpg scan_box=967,757,1203,846 size=700x264
2026-12-02 13:16:14 UTC  CROP  P05 P05_c01.jpg scan_box=501,1132,771,1222 size=700x233
2026-12-02 13:16:15 UTC  CROP  P06 P06_c01.jpg scan_box=1171,1564,1475,1698 size=700x309
2026-12-02 13:16:15 UTC  CROP  P07 P07_c01.jpg scan_box=638,1895,697,1983 size=469x700
2026-12-02 13:16:15 UTC  CROP  P08 P08_c01.jpg scan_box=752,1814,1004,1924 size=700x306
2026-12-02 13:16:15 UTC  CROP  P08 P08_c02.jpg scan_box=971,1799,1673,1952 size=700x153 on=page.jpg
2026-12-02 13:18:25 UTC  READINGS  places=8 letters=15 seen_sha256=bb5412379bf84e915a38d8ec00cfdc320c88b84145b994a709797ed389dc35d1
2026-12-02 13:19:17 UTC  CROP  P02 P02_c04.jpg scan_box=1186,329,1322,419 size=700x463
2026-12-02 13:21:35 UTC  APPLY  places=8 changed=4 page_sha256=e2032ce6750df09afc99f563111c0e7e458bbfac884258d76e22298495ef8f3c answers_sha256=f2e07ab2606cd0be547c63ad17e7bd232181c6cec389113cbd702ab3b854a298 unknown_commands=0
2026-12-02 13:21:35 UTC  DONE  all conditions hold
2026-12-02 13:23:21 UTC  APPLY  places=8 changed=4 page_sha256=e2032ce6750df09afc99f563111c0e7e458bbfac884258d76e22298495ef8f3c answers_sha256=52adfd0655db6786f8324582f4bdc09b4cfc5b725cade92dd42756cff8b6b248 unknown_commands=0
2026-12-02 13:23:22 UTC  DONE  all conditions hold
2026-12-02 13:25:02 UTC  DONE  all conditions hold
```
