# How the run worked: Q23_13_23_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_13_23_093

Page: cote 23, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:05 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=23
2026-12-02 09:10:44 UTC  CROP  P03 P03_c01.jpg scan_box=421,309,729,406 size=700x220
2026-12-02 09:10:45 UTC  CROP  P04 P04_c01.jpg scan_box=727,320,991,405 size=700x225
2026-12-02 09:10:45 UTC  CROP  P05 P05_c01.jpg scan_box=464,409,1013,493 size=700x107
2026-12-02 09:10:45 UTC  CROP  P05 P05_c02.jpg scan_box=478,497,1017,592 size=700x123
2026-12-02 09:10:45 UTC  CROP  P07 P07_c01.jpg scan_box=862,767,1180,832 size=700x143
2026-12-02 09:10:45 UTC  CROP  P09 P09_c01.jpg scan_box=598,961,1007,1061 size=700x171
2026-12-02 09:10:45 UTC  CROP  P10 P10_c01.jpg scan_box=1249,958,1449,1031 size=700x256
2026-12-02 09:10:46 UTC  CROP  P11 P11_c01.jpg scan_box=310,1178,965,1305 size=700x136
2026-12-02 09:10:46 UTC  CROP  P12 P12_c01.jpg scan_box=1040,1193,1325,1277 size=700x206
2026-12-02 09:10:46 UTC  CROP  P13 P13_c01.jpg scan_box=1161,1287,1652,1389 size=700x145
2026-12-02 09:10:46 UTC  CROP  P16 P16_c01.jpg scan_box=1153,1437,1519,1518 size=700x155
2026-12-02 09:10:46 UTC  CROP  P22 P22_c01.jpg scan_box=719,1780,835,1869 size=700x537
2026-12-02 09:10:47 UTC  CROP  P23 P23_c01.jpg scan_box=970,1909,1084,1992 size=700x510
2026-12-02 09:10:47 UTC  CROP  P23 P23_c02.jpg scan_box=1373,1912,1634,1990 size=700x209
2026-12-02 09:10:47 UTC  CROP  X01 X01_c01.jpg scan_box=659,330,749,385 size=700x428 on=G01
2026-12-02 09:11:32 UTC  READINGS  places=18 letters=36 seen_sha256=4e6c6db6dcd3f80d661d068407be60eba1d04abbf2c3d5421aa82a7162287930
2026-12-02 09:12:16 UTC  CROP  P05 P05_c03.jpg scan_box=862,502,992,572 size=700x377
2026-12-02 09:12:16 UTC  CROP  P23 P23_c03.jpg scan_box=483,1921,938,1994 size=700x112
2026-12-02 09:13:39 UTC  APPLY  places=18 changed=4 page_sha256=99b1d69229fc4caf77f0ebea336186304b596135461c18845cb3b8646d724593 answers_sha256=133553855d8394467a2601532e8cafeaaa930d1646ed816fdeb03b956723a6f7 unknown_commands=0
2026-12-02 09:13:39 UTC  DONE  all conditions hold
2026-12-02 09:40:11 UTC  DONE  all conditions hold
```
