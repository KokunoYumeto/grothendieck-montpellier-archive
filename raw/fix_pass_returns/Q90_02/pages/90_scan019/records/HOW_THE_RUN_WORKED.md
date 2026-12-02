# How the run worked: Q90_02_90_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_02_90_019

Page: cote 90, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:29 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=25
2026-12-02 11:32:13 UTC  CROP  P01 P01_c01.jpg scan_box=820,1943,878,1990 size=700x567 on=G07
2026-12-02 11:32:13 UTC  CROP  P09 P09_c01.jpg scan_box=981,960,1043,1020 size=700x677 on=G04
2026-12-02 11:32:13 UTC  CROP  P10 P10_c01.jpg scan_box=804,960,930,1021 size=700x339 on=G04
2026-12-02 11:32:13 UTC  CROP  P12 P12_c01.jpg scan_box=60,786,190,839 size=700x285 on=G04
2026-12-02 11:32:13 UTC  CROP  P16 P16_c01.jpg scan_box=699,545,1338,602 size=700x62 on=G02
2026-12-02 11:32:13 UTC  CROP  P22 P22_c01.jpg scan_box=1035,314,1320,358 size=700x108 on=G02
2026-12-02 11:32:13 UTC  CROP  P24 P24_c01.jpg scan_box=100,252,607,302 size=700x69 on=G01
2026-12-02 11:32:58 UTC  READINGS  places=7 letters=7 seen_sha256=4af7fae3cc29cde362ac9f281395337699fad841764250aedc16e2d81112dd1b
2026-12-02 11:35:04 UTC  APPLY  places=7 changed=1 page_sha256=3def2da881ec1c318c5bd2fd697273b6de4c1fa9dfff26cc473e0499589a4671 answers_sha256=c46dfd795167d8d742cffb5c7307e6f164250de40611177549a287789acedef9 unknown_commands=0
2026-12-02 11:35:04 UTC  DONE  all conditions hold
2026-12-02 12:06:53 UTC  DONE  all conditions hold
```
