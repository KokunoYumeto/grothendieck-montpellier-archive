# How the run worked: Q52_01_52_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_01_52_003

Page: cote 52, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:26 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=25
2026-12-02 11:30:51 UTC  CROP  P01 P01_c01.jpg scan_box=165,79,271,165 size=700x568
2026-12-02 11:30:52 UTC  CROP  P02 P02_c01.jpg scan_box=158,195,265,274 size=700x517
2026-12-02 11:30:52 UTC  CROP  P03 P03_c01.jpg scan_box=1426,141,1660,261 size=700x359
2026-12-02 11:30:52 UTC  CROP  P08 P08_c01.jpg scan_box=1394,572,1512,663 size=700x540
2026-12-02 11:30:52 UTC  CROP  P12 P12_c01.jpg scan_box=544,839,1228,937 size=700x100
2026-12-02 11:30:52 UTC  CROP  P17 P17_c01.jpg scan_box=906,1326,1011,1389 size=700x420
2026-12-02 11:30:53 UTC  CROP  P18 P18_c01.jpg scan_box=497,1410,735,1475 size=700x191
2026-12-02 11:30:53 UTC  CROP  P20 P20_c01.jpg scan_box=693,1498,1356,1629 size=700x138
2026-12-02 11:30:53 UTC  CROP  P21 P21_c01.jpg scan_box=730,1767,855,1822 size=700x308
2026-12-02 11:30:53 UTC  CROP  P22 P22_c01.jpg scan_box=1004,1846,1368,1920 size=700x142
2026-12-02 11:30:54 UTC  CROP  P24 P24_c01.jpg scan_box=687,1943,1567,2010 size=700x53
2026-12-02 11:30:54 UTC  CROP  P25 P25_c01.jpg scan_box=838,2026,1282,2089 size=700x99
2026-12-02 11:30:54 UTC  CROP  P26 P26_c01.jpg scan_box=15,883,217,1005 size=700x423
2026-12-02 11:30:54 UTC  CROP  P28 P28_c01.jpg scan_box=1588,1641,1672,1755 size=516x700
2026-12-02 11:31:20 UTC  CROP  P24 P24_c02.jpg scan_box=895,1938,1351,2013 size=700x115
2026-12-02 11:31:20 UTC  CROP  P28 P28_c02.jpg scan_box=11,2059,88,2148 size=606x700
2026-12-02 11:31:20 UTC  CROP  P12 P12_c02.jpg scan_box=1221,828,1542,903 size=700x164
2026-12-02 11:32:10 UTC  READINGS  places=17 letters=33 seen_sha256=e4d1781eeea5156b510f50b5289766c60c91103af2c93be6a9a4f10f78a31264
2026-12-02 11:33:45 UTC  CROP  P28 P28_c03.jpg scan_box=1423,137,1659,276 size=700x412 on=G01
2026-12-02 11:33:45 UTC  CROP  X01 X01_c01.jpg scan_box=771,1923,1164,2021 size=700x175 on=G05
2026-12-02 11:35:46 UTC  APPLY  places=17 changed=10 page_sha256=4c5da712eb26ee8fa41ad41b6f6c1e78edbb3104316a14c2887b41e6f7f011cd answers_sha256=eb7a5e245e5f79652573f1a8dd51fff53c42847d6497bf6e104bac6b3f2ec8f2 unknown_commands=0
2026-12-02 11:35:46 UTC  DONE-NOT-YET  1 missing
2026-12-02 11:35:55 UTC  CROP  P23 P23_c01.jpg scan_box=613,1953,716,2018 size=700x442
2026-12-02 11:36:04 UTC  APPLY  places=17 changed=10 page_sha256=4c5da712eb26ee8fa41ad41b6f6c1e78edbb3104316a14c2887b41e6f7f011cd answers_sha256=e2936e624bd139d302cf1c5ed07edaebee321fc61a5698362938a0a5a8122ed8 unknown_commands=0
2026-12-02 11:36:04 UTC  DONE  all conditions hold
2026-12-02 12:10:43 UTC  APPLY  places=17 changed=10 page_sha256=4c5da712eb26ee8fa41ad41b6f6c1e78edbb3104316a14c2887b41e6f7f011cd answers_sha256=081d8bb5643459ecc8bd06ca4d17fd7f8560cf3bf3511cd8369638faf10f88df unknown_commands=0
2026-12-02 12:10:43 UTC  DONE  all conditions hold
2026-12-02 12:14:08 UTC  DONE  all conditions hold
```
