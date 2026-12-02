# How the run worked: Q117_02_117_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_02_117_003

Page: cote 117, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:10 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=13
2026-12-02 12:11:30 UTC  CROP  P01 P01_c01.jpg scan_box=736,114,873,198 size=700x429
2026-12-02 12:11:31 UTC  CROP  P02 P02_c01.jpg scan_box=768,185,996,259 size=700x227
2026-12-02 12:11:31 UTC  CROP  P03 P03_c01.jpg scan_box=1322,144,1476,218 size=700x336
2026-12-02 12:11:31 UTC  CROP  P04 P04_c01.jpg scan_box=496,325,764,395 size=700x183
2026-12-02 12:11:31 UTC  CROP  P05 P05_c01.jpg scan_box=1345,383,1561,483 size=700x324
2026-12-02 12:11:32 UTC  CROP  P06 P06_c01.jpg scan_box=1279,525,1578,644 size=700x279 on=G02
2026-12-02 12:11:32 UTC  CROP  P07 P07_c01.jpg scan_box=420,499,537,641 size=577x700 on=G02
2026-12-02 12:11:32 UTC  CROP  P08 P08_c01.jpg scan_box=1083,671,1182,766 size=700x672
2026-12-02 12:11:32 UTC  CROP  P09 P09_c01.jpg scan_box=883,801,1223,926 size=700x257 on=page.jpg
2026-12-02 12:11:33 UTC  CROP  P10 P10_c01.jpg scan_box=890,934,1219,1074 size=700x298 on=page.jpg
2026-12-02 12:11:33 UTC  CROP  P11 P11_c01.jpg scan_box=158,937,479,1191 size=700x554 on=page.jpg
2026-12-02 12:11:33 UTC  CROP  P12 P12_c01.jpg scan_box=498,964,936,1142 size=700x284 on=page.jpg
2026-12-02 12:11:33 UTC  CROP  P13 P13_c01.jpg scan_box=1246,1252,1385,1322 size=700x353
2026-12-02 12:11:34 UTC  CROP  P14 P14_c01.jpg scan_box=1196,1418,1631,1535 size=700x188 on=page.jpg
2026-12-02 12:11:34 UTC  CROP  P15 P15_c01.jpg scan_box=37,1418,128,1539 size=526x700 on=page.jpg
2026-12-02 12:13:33 UTC  READINGS  places=14 letters=27 seen_sha256=55e13343397aa8f1047d7409fff8c8ed51233d2229fe7d99ef8ec5d61f160fd0
2026-12-02 12:15:52 UTC  CROP  P06 P06_c02.jpg scan_box=147,545,349,636 size=700x315 on=G02
2026-12-02 12:15:52 UTC  CROP  P15 P15_c02.jpg scan_box=1257,1508,1944,1592 size=700x86 on=page.jpg
2026-12-02 12:20:08 UTC  APPLY  places=14 changed=7 page_sha256=25137489661d31b430b0f9290342036f4ea50e1a4b7730ed6ab5aae4d6b80aed answers_sha256=5886b4017c7c3e5e13c1a46d462c98dc576a47ade6981a15258f6a122dbd520d unknown_commands=0
2026-12-02 12:20:08 UTC  DONE  all conditions hold
2026-12-02 12:51:34 UTC  DONE  all conditions hold
```
