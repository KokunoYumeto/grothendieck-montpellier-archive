# How the run worked: Q90_02_90_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_02_90_020

Page: cote 90, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:05 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=24
2026-12-02 11:37:29 UTC  CROP  P01 P01_c01.jpg scan_box=952,15,1623,133 size=700x123 on=page.jpg
2026-12-02 11:37:29 UTC  CROP  P02 P02_c01.jpg scan_box=603,411,963,506 size=700x185
2026-12-02 11:37:29 UTC  CROP  P03 P03_c01.jpg scan_box=373,546,755,604 size=700x106
2026-12-02 11:37:29 UTC  CROP  P04 P04_c01.jpg scan_box=736,546,799,589 size=700x478
2026-12-02 11:37:30 UTC  CROP  P05 P05_c01.jpg scan_box=790,533,1285,601 size=700x96
2026-12-02 11:37:30 UTC  CROP  P06 P06_c01.jpg scan_box=1262,533,1588,601 size=700x146
2026-12-02 11:37:30 UTC  CROP  P07 P07_c01.jpg scan_box=319,597,521,667 size=700x243
2026-12-02 11:37:30 UTC  CROP  P09 P09_c01.jpg scan_box=942,595,1036,683 size=700x655
2026-12-02 11:37:30 UTC  CROP  P12 P12_c01.jpg scan_box=1090,754,1187,818 size=700x462
2026-12-02 11:37:30 UTC  CROP  P13 P13_c01.jpg scan_box=493,978,693,1060 size=700x287
2026-12-02 11:37:31 UTC  CROP  P14 P14_c01.jpg scan_box=290,1060,456,1162 size=700x430
2026-12-02 11:37:31 UTC  CROP  P14 P14_c02.jpg scan_box=517,1056,881,1149 size=700x179
2026-12-02 11:37:31 UTC  CROP  P15 P15_c01.jpg scan_box=321,1372,467,1447 size=700x360
2026-12-02 11:37:31 UTC  CROP  P16 P16_c01.jpg scan_box=1014,1360,1231,1455 size=700x306
2026-12-02 11:37:31 UTC  CROP  P17 P17_c01.jpg scan_box=388,1516,607,1627 size=700x355
2026-12-02 11:37:32 UTC  CROP  P17 P17_c02.jpg scan_box=672,1499,921,1604 size=700x295
2026-12-02 11:37:32 UTC  CROP  P18 P18_c01.jpg scan_box=977,1618,1230,1706 size=700x243
2026-12-02 11:37:32 UTC  CROP  P19 P19_c01.jpg scan_box=625,1714,882,1803 size=700x242
2026-12-02 11:37:32 UTC  CROP  P21 P21_c01.jpg scan_box=1142,1771,1330,1856 size=700x316
2026-12-02 11:37:32 UTC  CROP  P22 P22_c01.jpg scan_box=365,1900,488,1987 size=700x495
2026-12-02 11:37:33 UTC  CROP  P23 P23_c01.jpg scan_box=618,1898,1066,1974 size=700x119
2026-12-02 11:37:33 UTC  CROP  P24 P24_c01.jpg scan_box=961,1874,1257,1976 size=700x241
2026-12-02 11:39:12 UTC  READINGS  places=21 letters=42 seen_sha256=356b14abd5d1a394bd47c9c38dcbf365b101ba0adcab8a7a87a140c799277c67
2026-12-02 11:42:18 UTC  CROP  P24 P24_c02.jpg scan_box=1262,1862,1382,1967 size=700x612
2026-12-02 11:45:00 UTC  APPLY  places=21 changed=10 page_sha256=f30fbef8d32638b4a77815823a351c763e5032820ea5e83ff6d66cc1cf686348 answers_sha256=44325422df58dea485efe4814cdfaca788d731c533d3faa85ae1b9c283a59153 unknown_commands=0
2026-12-02 11:45:00 UTC  DONE  all conditions hold
2026-12-02 12:06:53 UTC  DONE  all conditions hold
```
