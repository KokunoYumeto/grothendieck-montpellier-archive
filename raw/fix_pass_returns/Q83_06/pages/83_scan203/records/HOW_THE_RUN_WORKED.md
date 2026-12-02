# How the run worked: Q83_06_83_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_06_83_203

Page: cote 83, scan 203. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:17:03 UTC  PLACES  places=12 pictures=2 his=0 placed_by_map=2
2026-12-02 12:18:03 UTC  CROP  P01 P01_c01.jpg scan_box=95,7,451,324 size=700x623 on=page.jpg
2026-12-02 12:18:04 UTC  CROP  P07 P07_c01.jpg scan_box=143,15,240,92 size=700x556 on=page.jpg
2026-12-02 12:18:04 UTC  CROP  P10 P10_c01.jpg scan_box=287,223,375,316 size=662x700 on=page.jpg
2026-12-02 12:18:04 UTC  CROP  P11 P11_c01.jpg scan_box=275,610,613,735 size=700x259
2026-12-02 12:18:04 UTC  CROP  P12 P12_c01.jpg scan_box=371,1422,591,1518 size=700x305
2026-12-02 12:18:04 UTC  CROP  P13 P13_c01.jpg scan_box=122,2078,897,2204 size=700x114
2026-12-02 12:18:04 UTC  CROP  P13 P13_c02.jpg scan_box=947,2056,1543,2187 size=700x154
2026-12-02 12:18:05 UTC  CROP  P13 P13_c03.jpg scan_box=378,2185,1012,2304 size=700x131
2026-12-02 12:18:05 UTC  CROP  P14 P14_c01.jpg scan_box=1261,131,1609,332 size=700x404 on=page.jpg
2026-12-02 12:18:05 UTC  CROP  P16 P16_c01.jpg scan_box=1123,1544,1652,2001 size=700x605 on=G02
2026-12-02 12:19:24 UTC  CROP  P01 P01_c02.jpg scan_box=375,179,439,256 size=582x700 on=page.jpg
2026-12-02 12:19:24 UTC  CROP  P03 P03_c01.jpg scan_box=347,111,427,176 size=700x569 on=page.jpg
2026-12-02 12:19:24 UTC  CROP  P05 P05_c01.jpg scan_box=291,15,363,76 size=700x593 on=page.jpg
2026-12-02 12:19:24 UTC  CROP  P06 P06_c01.jpg scan_box=211,11,276,68 size=700x614 on=page.jpg
2026-12-02 12:19:24 UTC  CROP  P08 P08_c01.jpg scan_box=263,63,335,136 size=690x700 on=page.jpg
2026-12-02 12:19:25 UTC  CROP  P11 P11_c02.jpg scan_box=91,384,448,569 size=700x363
2026-12-02 12:19:25 UTC  CROP  P12 P12_c02.jpg scan_box=378,1859,964,1956 size=700x116
2026-12-02 12:19:25 UTC  CROP  P13 P13_c04.jpg scan_box=566,2201,736,2275 size=700x305
2026-12-02 12:20:44 UTC  READINGS  places=12 letters=23 seen_sha256=d315440983a4939c94e7538f27a6bc27d62100920f80b4bb083d5188b2a7a1b1
2026-12-02 12:22:57 UTC  CROP  X01 X01_c01.jpg scan_box=159,155,283,260 size=700x593 on=page.jpg
2026-12-02 12:22:58 UTC  CROP  X02 X02_c01.jpg scan_box=119,35,268,136 size=700x474 on=page.jpg
2026-12-02 12:24:25 UTC  APPLY  places=12 changed=6 page_sha256=4fa3895dd4c2fa07f79fe59e1f5db6c4c57ad94473c97e7c260f2381b228ed3a answers_sha256=36f4b1ca68fcd9108988cf05a6765f23af3523a49794a48f278d4ae9dcb1963f unknown_commands=0
2026-12-02 12:24:26 UTC  DONE  all conditions hold
2026-12-02 12:55:25 UTC  DONE  all conditions hold
```
