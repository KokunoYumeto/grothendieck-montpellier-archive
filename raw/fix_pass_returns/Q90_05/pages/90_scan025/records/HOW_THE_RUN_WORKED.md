# How the run worked: Q90_05_90_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_05_90_025

Page: cote 90, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: X03 (none (G02 x1.00)).

## The log

```
2026-12-02 09:28:45 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=68
2026-12-02 09:32:14 UTC  CROP  P03 P03_c01.jpg scan_box=353,1958,504,2019 size=700x283 on=G07
2026-12-02 09:32:14 UTC  CROP  P05 P05_c01.jpg scan_box=63,1975,154,2015 size=700x308 on=G07
2026-12-02 09:32:14 UTC  CROP  P06 P06_c01.jpg scan_box=607,1904,739,1965 size=700x323 on=G07
2026-12-02 09:32:14 UTC  CROP  P22 P22_c01.jpg scan_box=551,1656,726,1721 size=700x260 on=G06
2026-12-02 09:32:14 UTC  CROP  P24 P24_c01.jpg scan_box=219,1656,376,1738 size=700x366 on=G06
2026-12-02 09:32:14 UTC  CROP  P29 P29_c01.jpg scan_box=186,1506,441,1560 size=700x148 on=G06
2026-12-02 09:32:15 UTC  CROP  P32 P32_c01.jpg scan_box=1039,1341,1164,1394 size=700x297 on=G05
2026-12-02 09:32:15 UTC  CROP  P33 P33_c01.jpg scan_box=778,1347,828,1391 size=700x616 on=G05
2026-12-02 09:32:15 UTC  CROP  P34 P34_c01.jpg scan_box=518,1352,688,1392 size=700x165 on=G05
2026-12-02 09:32:15 UTC  CROP  P40 P40_c01.jpg scan_box=126,1161,207,1206 size=700x389 on=G04
2026-12-02 09:32:15 UTC  CROP  P46 P46_c01.jpg scan_box=501,784,611,846 size=700x395 on=G03
2026-12-02 09:32:15 UTC  CROP  P49 P49_c01.jpg scan_box=574,587,828,655 size=700x187 on=G03
2026-12-02 09:32:15 UTC  CROP  P50 P50_c01.jpg scan_box=231,587,427,638 size=700x182 on=G03
2026-12-02 09:32:16 UTC  CROP  P54 P54_c01.jpg scan_box=374,481,426,532 size=700x687 on=G02
2026-12-02 09:32:16 UTC  CROP  P55 P55_c01.jpg scan_box=265,482,375,536 size=700x344 on=G02
2026-12-02 09:32:16 UTC  CROP  P57 P57_c01.jpg scan_box=1032,374,1174,440 size=700x325 on=G02
2026-12-02 09:32:16 UTC  CROP  P58 P58_c01.jpg scan_box=475,369,543,426 size=700x587 on=G02
2026-12-02 09:32:16 UTC  CROP  P60 P60_c01.jpg scan_box=488,325,589,384 size=700x409 on=G02
2026-12-02 09:32:16 UTC  CROP  P61 P61_c01.jpg scan_box=850,270,974,336 size=700x373 on=G01
2026-12-02 09:32:16 UTC  CROP  P66 P66_c01.jpg scan_box=678,108,751,178 size=700x671 on=G01
2026-12-02 09:36:09 UTC  READINGS  places=20 letters=20 seen_sha256=9bb3a09f255981e63728d85e77d7b6fcd25ae6697e345242b7d5f94f913a9356
2026-12-02 09:38:56 UTC  CROP  P55 P55_c02.jpg scan_box=87,334,378,536 size=700x486 on=G02
2026-12-02 09:38:56 UTC  CROP  X01 X01_c01.jpg scan_box=1028,583,1295,662 size=700x207 on=G03
2026-12-02 09:41:22 UTC  CROP  X02 X02_c01.jpg scan_box=1094,1438,1278,1501 size=700x240 on=G06
2026-12-02 09:46:53 UTC  APPLY  places=20 changed=15 page_sha256=a8e668874cbc1dae92adf445393087a130946847b6e9e4925bc1d0076db570d2 answers_sha256=e8907cbabf7c79334a43ab94b246a40966dde529b32521d7709fb5ebed7e1967 unknown_commands=0
2026-12-02 09:46:53 UTC  DONE  all conditions hold
2026-12-02 09:54:49 UTC  APPLY  places=20 changed=15 page_sha256=a8e668874cbc1dae92adf445393087a130946847b6e9e4925bc1d0076db570d2 answers_sha256=f71f751c40b34c21755fd3a80a1e2f16cc4172f98512259c76551de5888adc06 unknown_commands=0
2026-12-02 09:54:49 UTC  DONE  all conditions hold
2026-12-02 09:54:51 UTC  DONE  all conditions hold
```
