# How the run worked: Q134x2_15_134-2_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_15_134-2_023

Page: cote 134-2, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:39 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=22
2026-12-02 08:31:37 UTC  CROP  P01 P01_c01.jpg scan_box=816,39,904,128 size=692x700 on=page.jpg
2026-12-02 08:31:37 UTC  CROP  P02 P02_c01.jpg scan_box=493,149,545,193 size=700x592
2026-12-02 08:31:37 UTC  CROP  P04 P04_c01.jpg scan_box=333,187,442,249 size=700x398
2026-12-02 08:31:37 UTC  CROP  P05 P05_c01.jpg scan_box=828,198,896,249 size=700x525
2026-12-02 08:31:38 UTC  CROP  P11 P11_c01.jpg scan_box=968,1028,1084,1100 size=700x434
2026-12-02 08:31:38 UTC  CROP  P14 P14_c01.jpg scan_box=1436,1230,1672,1301 size=700x211
2026-12-02 08:31:38 UTC  CROP  P16 P16_c01.jpg scan_box=1399,1364,1545,1418 size=700x259
2026-12-02 08:31:38 UTC  CROP  P20 P20_c01.jpg scan_box=562,2000,826,2054 size=700x143
2026-12-02 08:31:38 UTC  CROP  P22 P22_c01.jpg scan_box=749,2207,828,2271 size=700x567
2026-12-02 08:31:38 UTC  CROP  P23 P23_c01.jpg scan_box=16,1205,204,1450 size=537x700 on=page.jpg
2026-12-02 08:34:21 UTC  READINGS  places=10 letters=10 seen_sha256=8289817db8ed19d23ff43761dafb665d9fd6799ab91724dd0dec711bb27429d5
2026-12-02 08:35:55 UTC  CROP  X01 X01_c01.jpg scan_box=1580,86,1674,196 size=598x700 on=G01
2026-12-02 08:35:56 UTC  CROP  X02 X02_c01.jpg scan_box=1172,654,1472,739 size=700x198 on=page.jpg
2026-12-02 08:37:21 UTC  APPLY  places=10 changed=8 page_sha256=056a57f762e52a1e900d50211494acfcc4bffe2f7364dc696eead8e1a101cea9 answers_sha256=1ad43293006f9aeadad2e05fd5658b9346217ceaf021cec8c63e7b5a8998d92a unknown_commands=0
2026-12-02 08:37:21 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
