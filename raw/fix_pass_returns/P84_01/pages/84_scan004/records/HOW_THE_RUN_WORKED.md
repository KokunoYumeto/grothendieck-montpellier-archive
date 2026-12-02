# How the run worked: P84_01_84_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_01_84_004

Page: cote 84, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 08:26:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:08:45 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=13
2026-12-02 08:09:27 UTC  CROP  P01 P01_c01.jpg scan_box=156,254,353,330 size=700x270
2026-12-02 08:09:27 UTC  CROP  P05 P05_c01.jpg scan_box=37,313,538,436 size=700x172
2026-12-02 08:09:27 UTC  CROP  P05 P05_c02.jpg scan_box=614,417,1030,486 size=700x116
2026-12-02 08:09:27 UTC  CROP  P06 P06_c01.jpg scan_box=889,465,1313,679 size=700x353
2026-12-02 08:09:27 UTC  CROP  P06 P06_c02.jpg scan_box=898,699,1234,987 size=700x600
2026-12-02 08:09:27 UTC  CROP  P06 P06_c03.jpg scan_box=1405,699,1664,998 size=606x700
2026-12-02 08:09:28 UTC  CROP  P07 P07_c01.jpg scan_box=41,1076,369,1375 size=700x638
2026-12-02 08:09:28 UTC  CROP  P07 P07_c02.jpg scan_box=54,1366,394,1609 size=700x500
2026-12-02 08:09:28 UTC  CROP  P07 P07_c03.jpg scan_box=332,1282,785,1487 size=700x317
2026-12-02 08:09:28 UTC  CROP  P08 P08_c01.jpg scan_box=1207,1191,1408,1284 size=700x324 on=G04
2026-12-02 08:09:28 UTC  CROP  P10 P10_c01.jpg scan_box=144,1637,469,1831 size=700x418 on=G05
2026-12-02 08:09:29 UTC  CROP  P11 P11_c01.jpg scan_box=157,1844,504,2055 size=700x426
2026-12-02 08:09:29 UTC  CROP  P11 P11_c02.jpg scan_box=170,2035,549,2355 size=700x591
2026-12-02 08:09:29 UTC  CROP  P12 P12_c01.jpg scan_box=843,1906,1210,2016 size=700x210
2026-12-02 08:09:29 UTC  CROP  P14 P14_c01.jpg scan_box=43,422,158,736 size=256x700 on=G02
2026-12-02 08:09:29 UTC  CROP  P14 P14_c02.jpg scan_box=51,726,159,1042 size=239x700 on=G02
2026-12-02 08:12:06 UTC  READINGS  places=9 letters=17 seen_sha256=33cbb5411f37ab591c5f053a4a7f932de60cf5dc076e0c012c010d6147c13301
2026-12-02 08:12:56 UTC  CROP  P10 P10_c02.jpg scan_box=615,1688,730,1754 size=700x402 on=G05
2026-12-02 08:14:25 UTC  APPLY  places=9 changed=6 page_sha256=08e34c06b147700dcb2816d6be82b9f2c4d436f735653a0b12b55ff1ab575ebf answers_sha256=021c7240e9dd5847b541e8a37a03781f375a1125506dea7763029ab72717f854 unknown_commands=0
2026-12-02 08:14:25 UTC  DONE  all conditions hold
2026-12-02 08:26:35 UTC  DONE  all conditions hold
```
