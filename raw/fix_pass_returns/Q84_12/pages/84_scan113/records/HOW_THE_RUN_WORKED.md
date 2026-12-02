# How the run worked: Q84_12_84_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_12_84_113

Page: cote 84, scan 113. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: P09 (none (G02 x0.86)).

## The log

```
2026-12-02 12:03:40 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-02 12:04:58 UTC  CROP  P01 P01_c01.jpg scan_box=497,426,811,508 size=700x183
2026-12-02 12:04:58 UTC  CROP  P01 P01_c02.jpg scan_box=779,395,1131,635 size=700x477 on=page.jpg
2026-12-02 12:04:58 UTC  CROP  P03 P03_c01.jpg scan_box=337,881,742,983 size=700x176
2026-12-02 12:04:59 UTC  CROP  P06 P06_c01.jpg scan_box=680,1110,827,1186 size=700x362
2026-12-02 12:04:59 UTC  CROP  P06 P06_c02.jpg scan_box=820,1093,1027,1182 size=700x301
2026-12-02 12:04:59 UTC  CROP  P10 P10_c01.jpg scan_box=253,1468,479,1569 size=700x313
2026-12-02 12:04:59 UTC  CROP  P12 P12_c01.jpg scan_box=262,1671,538,1775 size=700x264
2026-12-02 12:05:00 UTC  CROP  P12 P12_c02.jpg scan_box=589,1665,1057,1780 size=700x172
2026-12-02 12:05:00 UTC  CROP  P12 P12_c03.jpg scan_box=1182,1641,1554,1738 size=700x183
2026-12-02 12:05:00 UTC  CROP  P14 P14_c01.jpg scan_box=672,1907,1181,1998 size=700x125
2026-12-02 12:05:00 UTC  CROP  P14 P14_c02.jpg scan_box=784,1998,1335,2121 size=700x156
2026-12-02 12:05:00 UTC  CROP  P15 P15_c01.jpg scan_box=722,2141,1100,2250 size=700x202
2026-12-02 12:05:01 UTC  CROP  P15 P15_c02.jpg scan_box=1070,2132,1406,2346 size=700x446
2026-12-02 12:05:01 UTC  CROP  P16 P16_c01.jpg scan_box=275,507,611,731 size=700x467 on=page.jpg
2026-12-02 12:05:01 UTC  CROP  X01 X01_c01.jpg scan_box=995,1778,1235,1850 size=700x210 on=G03
2026-12-02 12:07:24 UTC  CROP  P15 P15_c03.jpg scan_box=1061,2131,1192,2215 size=700x449
2026-12-02 12:08:07 UTC  READINGS  places=11 letters=22 seen_sha256=ebf9950b7943a0c8c8f5112a69eebec4aded686b826f8e1d073357948a13a7c3
2026-12-02 12:12:07 UTC  APPLY  places=11 changed=7 page_sha256=0c73c283e5a7342ff9b7071087653b754ba1d6784c4c4e9d14440dd867aee952 answers_sha256=1e0d337de7c5b399dace84ebf2c8a32b6c7485773b66564979710501a8d005a0 unknown_commands=0
2026-12-02 12:12:07 UTC  DONE  all conditions hold
2026-12-02 12:13:59 UTC  APPLY  places=11 changed=7 page_sha256=0c73c283e5a7342ff9b7071087653b754ba1d6784c4c4e9d14440dd867aee952 answers_sha256=7866c5a228b583aea866f29cb16c769d59c02b21038f323177dde8abc9444cae unknown_commands=0
2026-12-02 12:13:59 UTC  DONE  all conditions hold
2026-12-02 12:18:44 UTC  DONE  all conditions hold
```
