# How the run worked: Q25_25_25_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_25_25_119

Page: cote 25, scan 119. Written by tools/done.py from out/progress.log, 2026-12-03 18:47:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:42:42 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=23
2026-12-03 18:43:49 UTC  CROP  P06 P06_c01.jpg scan_box=1609,396,1676,450 size=700x564
2026-12-03 18:43:50 UTC  CROP  P08 P08_c01.jpg scan_box=414,465,523,525 size=700x385
2026-12-03 18:43:50 UTC  CROP  P08 P08_c02.jpg scan_box=603,462,911,541 size=700x180
2026-12-03 18:43:50 UTC  CROP  P09 P09_c01.jpg scan_box=313,534,384,600 size=700x651
2026-12-03 18:43:51 UTC  CROP  P10 P10_c01.jpg scan_box=900,690,974,743 size=700x501
2026-12-03 18:43:51 UTC  CROP  P11 P11_c01.jpg scan_box=964,683,1241,759 size=700x192
2026-12-03 18:43:52 UTC  CROP  P16 P16_c01.jpg scan_box=292,1402,419,1493 size=700x502
2026-12-03 18:43:52 UTC  CROP  P19 P19_c01.jpg scan_box=367,1621,447,1686 size=700x569
2026-12-03 18:43:53 UTC  CROP  P24 P24_c01.jpg scan_box=7,599,198,874 size=486x700 on=page.jpg
2026-12-03 18:44:53 UTC  READINGS  places=8 letters=8 seen_sha256=0a7b25acf75775d8aff17e7b640cf073827cab6c11b9bd0e054ed4162d5219a8
2026-12-03 18:46:08 UTC  CROP  P13 P13_c01.jpg scan_box=488,826,696,879 size=700x178 on=G03
2026-12-03 18:46:08 UTC  CROP  X02 X02_c01.jpg scan_box=636,1441,864,1483 size=700x129 on=G05
2026-12-03 18:47:31 UTC  APPLY  places=8 changed=9 page_sha256=a44ca25975e21ac4338e4018962d2c563f4ecfa79622ced8ae52cb11396c402e answers_sha256=bddc28c8c6c48e1cf43fd8c4ebfcb43ca4a50a1cec55701a0b0f47bda8cbf76d unknown_commands=0
2026-12-03 18:47:31 UTC  DONE-NOT-YET  1 missing
2026-12-03 18:47:35 UTC  CROP  X01 X01_c01.jpg scan_box=213,463,404,529 size=700x242 on=G02
2026-12-03 18:47:44 UTC  APPLY  places=8 changed=9 page_sha256=a44ca25975e21ac4338e4018962d2c563f4ecfa79622ced8ae52cb11396c402e answers_sha256=bddc28c8c6c48e1cf43fd8c4ebfcb43ca4a50a1cec55701a0b0f47bda8cbf76d unknown_commands=0
2026-12-03 18:47:44 UTC  DONE  all conditions hold
```
