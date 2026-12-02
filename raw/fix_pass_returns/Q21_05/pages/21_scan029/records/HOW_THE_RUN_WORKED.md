# How the run worked: Q21_05_21_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_05_21_029

Page: cote 21, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:21 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=26
2026-12-02 09:05:00 UTC  CROP  P01 P01_c01.jpg scan_box=1005,107,1215,232 size=700x417
2026-12-02 09:05:00 UTC  CROP  P02 P02_c01.jpg scan_box=1091,253,1331,330 size=700x225
2026-12-02 09:05:00 UTC  CROP  P04 P04_c01.jpg scan_box=363,548,479,632 size=700x507
2026-12-02 09:05:01 UTC  CROP  P05 P05_c01.jpg scan_box=581,785,801,891 size=700x337
2026-12-02 09:05:01 UTC  CROP  P06 P06_c01.jpg scan_box=819,783,1470,908 size=700x134
2026-12-02 09:05:01 UTC  CROP  P12 P12_c01.jpg scan_box=1258,1105,1689,1206 size=700x164
2026-12-02 09:05:01 UTC  CROP  P12 P12_c02.jpg scan_box=1182,1164,1662,1315 size=700x220
2026-12-02 09:05:01 UTC  CROP  P14 P14_c01.jpg scan_box=1135,1362,1205,1453 size=538x700
2026-12-02 09:05:02 UTC  CROP  P16 P16_c01.jpg scan_box=335,1463,480,1541 size=700x377
2026-12-02 09:05:02 UTC  CROP  P18 P18_c01.jpg scan_box=1073,1460,1354,1558 size=700x244
2026-12-02 09:05:50 UTC  CROP  P19 P19_c01.jpg scan_box=1300,1576,1440,1672 size=700x480
2026-12-02 09:05:50 UTC  CROP  P20 P20_c01.jpg scan_box=357,1696,463,1771 size=700x495
2026-12-02 09:05:51 UTC  CROP  P21 P21_c01.jpg scan_box=576,1692,836,1791 size=700x267
2026-12-02 09:05:51 UTC  CROP  P22 P22_c01.jpg scan_box=1008,1686,1274,1780 size=700x247
2026-12-02 09:05:51 UTC  CROP  P23 P23_c01.jpg scan_box=644,1902,899,1966 size=700x176
2026-12-02 09:05:51 UTC  CROP  P26 P26_c01.jpg scan_box=406,2063,690,2135 size=700x177
2026-12-02 09:05:51 UTC  CROP  P27 P27_c01.jpg scan_box=46,425,338,713 size=700x690 on=page.jpg
2026-12-02 09:08:02 UTC  READINGS  places=19 letters=36 seen_sha256=c310b131d55aa3ed88380589bda3b0569747b35d2a370bc5ad54d179d486a92f
2026-12-02 09:09:49 UTC  CROP  P12 P12_c03.jpg scan_box=1354,1120,1468,1180 size=700x368
2026-12-02 09:09:49 UTC  CROP  P12 P12_c04.jpg scan_box=1601,1111,1689,1187 size=700x605
2026-12-02 09:09:49 UTC  CROP  P26 P26_c02.jpg scan_box=557,2067,687,2131 size=700x345
2026-12-02 09:09:50 UTC  CROP  P27 P27_c02.jpg scan_box=126,571,238,667 size=700x600 on=page.jpg
2026-12-02 09:10:21 UTC  CROP  X01 X01_c01.jpg scan_box=1015,1166,1146,1237 size=700x379 on=G02
2026-12-02 09:12:25 UTC  CROP  X02 X02_c01.jpg scan_box=1014,1689,1127,1777 size=700x545 on=G03
2026-12-02 09:14:17 UTC  APPLY  places=19 changed=8 page_sha256=a4051b79ce16845c125087acdd0784d9417ad3d1b4bc2982eab454ebcb4e87fd answers_sha256=c2063b8073fb85b29926cb7b82ba8a88c91d37372b164714cdce7690d30656c2 unknown_commands=0
2026-12-02 09:14:17 UTC  DONE  all conditions hold
2026-12-02 09:16:23 UTC  DONE  all conditions hold
```
