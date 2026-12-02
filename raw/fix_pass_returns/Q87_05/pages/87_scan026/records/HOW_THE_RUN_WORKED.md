# How the run worked: Q87_05_87_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_05_87_026

Page: cote 87, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:14 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=21
2026-12-02 08:33:40 UTC  CROP  P01 P01_c01.jpg scan_box=442,173,743,262 size=700x207
2026-12-02 08:33:40 UTC  CROP  P03 P03_c01.jpg scan_box=828,336,1099,400 size=700x165
2026-12-02 08:33:40 UTC  CROP  P04 P04_c01.jpg scan_box=242,480,677,598 size=700x190 on=G02
2026-12-02 08:33:40 UTC  CROP  P06 P06_c01.jpg scan_box=1052,583,1256,688 size=700x360
2026-12-02 08:33:41 UTC  CROP  P07 P07_c01.jpg scan_box=1394,569,1645,682 size=700x315
2026-12-02 08:33:41 UTC  CROP  P08 P08_c01.jpg scan_box=785,674,1158,780 size=700x199
2026-12-02 08:33:41 UTC  CROP  P09 P09_c01.jpg scan_box=1193,779,1300,872 size=700x608
2026-12-02 08:33:41 UTC  CROP  P13 P13_c01.jpg scan_box=1342,1052,1493,1114 size=700x287
2026-12-02 08:33:41 UTC  CROP  P16 P16_c01.jpg scan_box=346,1259,700,1339 size=700x158
2026-12-02 08:33:41 UTC  CROP  P18 P18_c01.jpg scan_box=966,1490,1079,1569 size=700x489
2026-12-02 08:33:42 UTC  CROP  P19 P19_c01.jpg scan_box=302,1636,401,1730 size=700x665
2026-12-02 08:33:42 UTC  CROP  P20 P20_c01.jpg scan_box=708,2140,971,2261 size=700x322
2026-12-02 08:33:42 UTC  CROP  P21 P21_c01.jpg scan_box=1088,2094,1212,2212 size=700x666
2026-12-02 08:34:52 UTC  READINGS  places=16 letters=32 seen_sha256=cea9cab1f16e391db3287589f2634adbfd2efc8a3e33567d50fcdf3e991aef46
2026-12-02 08:36:16 UTC  CROP  P01 P01_c02.jpg scan_box=1244,21,1453,92 size=700x238
2026-12-02 08:36:48 UTC  CROP  P02 P02_c01.jpg scan_box=241,290,524,364 size=700x183
2026-12-02 08:38:40 UTC  APPLY  places=16 changed=5 page_sha256=539526ff0755aef3cacada5d4d6f1dbb61e11c7b2e1a5fef79a0e2a81a5c64d0 answers_sha256=987e565478ff9a2eb1764a5798ee327332ede0636d56e9bab10c5df68bb30a15 unknown_commands=0
2026-12-02 08:38:40 UTC  DONE  all conditions hold
2026-12-02 09:20:59 UTC  DONE  all conditions hold
2026-12-02 09:24:30 UTC  DONE  all conditions hold
```
