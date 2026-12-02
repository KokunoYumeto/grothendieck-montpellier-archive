# How the run worked: Q12s_03_12_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_03_12_038

Page: cote 12, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 15:47:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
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
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:03 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=14
2026-12-02 15:44:14 UTC  CROP  P03 P03_c01.jpg scan_box=1045,213,1210,402 size=611x700
2026-12-02 15:44:14 UTC  CROP  P05 P05_c01.jpg scan_box=892,506,1148,577 size=700x194
2026-12-02 15:44:15 UTC  CROP  P05 P05_c02.jpg scan_box=886,614,1154,703 size=700x232
2026-12-02 15:44:15 UTC  CROP  P06 P06_c01.jpg scan_box=532,822,654,924 size=700x585
2026-12-02 15:44:15 UTC  CROP  P11 P11_c01.jpg scan_box=1236,1725,1422,1820 size=700x358
2026-12-02 15:44:16 UTC  CROP  P11 P11_c02.jpg scan_box=868,1747,1030,1827 size=700x346
2026-12-02 15:44:16 UTC  CROP  P12 P12_c01.jpg scan_box=711,1869,814,1913 size=700x299
2026-12-02 15:44:17 UTC  CROP  P13 P13_c01.jpg scan_box=956,1847,1639,2022 size=700x179 on=page.jpg
2026-12-02 15:44:17 UTC  CROP  P16 P16_c01.jpg scan_box=30,2030,160,2133 size=700x555
2026-12-02 15:44:18 UTC  CROP  P04 P04_c01.jpg scan_box=719,447,934,519 size=700x234
2026-12-02 15:45:03 UTC  CROP  P13 P13_c02.jpg scan_box=1419,1872,1497,1958 size=635x700
2026-12-02 15:45:04 UTC  CROP  P10 P10_c01.jpg scan_box=106,1268,915,1653 size=700x333 on=page.jpg
2026-12-02 15:45:43 UTC  READINGS  places=7 letters=9 seen_sha256=dd10179657ca43289786e79d2fcae7df8e19bd46e245fc820c84b41651f355be
2026-12-02 15:46:29 UTC  CROP  X01 X01_c01.jpg scan_box=507,468,617,536 size=700x433 on=G01
2026-12-02 15:47:33 UTC  APPLY  places=7 changed=6 page_sha256=1aea36068c6a6266f07118b95f0ccd53fca1d8508e97200527c0930ee5346b28 answers_sha256=dc30dfdac804d3d517299eac7309c84cc670742380f4f5749964edb1667c4a94 unknown_commands=0
2026-12-02 15:47:33 UTC  DONE  all conditions hold
```
