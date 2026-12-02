# How the run worked: Q127_02_127_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_02_127_008

Page: cote 127, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:23:08 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=32
2026-12-02 11:24:50 UTC  CROP  P01 P01_c01.jpg scan_box=95,191,169,260 size=700x653
2026-12-02 11:24:50 UTC  CROP  P03 P03_c01.jpg scan_box=521,332,724,396 size=700x221
2026-12-02 11:24:50 UTC  CROP  P05 P05_c01.jpg scan_box=848,342,933,402 size=700x494
2026-12-02 11:24:50 UTC  CROP  P10 P10_c01.jpg scan_box=1290,381,1483,435 size=700x196
2026-12-02 11:24:51 UTC  CROP  P11 P11_c01.jpg scan_box=1468,371,1620,443 size=700x332
2026-12-02 11:24:51 UTC  CROP  P13 P13_c01.jpg scan_box=344,452,762,514 size=700x104
2026-12-02 11:24:51 UTC  CROP  P15 P15_c01.jpg scan_box=257,518,387,589 size=700x382 on=G02
2026-12-02 11:24:51 UTC  CROP  P16 P16_c01.jpg scan_box=511,506,661,565 size=700x275 on=G02
2026-12-02 11:24:51 UTC  CROP  P20 P20_c01.jpg scan_box=230,691,408,820 size=700x507 on=G03
2026-12-02 11:24:51 UTC  CROP  P21 P21_c01.jpg scan_box=462,715,565,757 size=700x285 on=G03
2026-12-02 11:24:52 UTC  CROP  P22 P22_c01.jpg scan_box=865,657,978,735 size=700x483 on=G03
2026-12-02 11:24:52 UTC  CROP  P23 P23_c01.jpg scan_box=372,801,443,875 size=672x700 on=G03
2026-12-02 11:24:52 UTC  CROP  P24 P24_c01.jpg scan_box=848,803,1159,849 size=700x104 on=G03
2026-12-02 11:24:52 UTC  CROP  P25 P25_c01.jpg scan_box=588,824,1123,955 size=700x171
2026-12-02 11:24:52 UTC  CROP  P25 P25_c02.jpg scan_box=1124,850,1623,1017 size=700x234
2026-12-02 11:24:52 UTC  CROP  P26 P26_c01.jpg scan_box=889,1026,1441,1119 size=700x118
2026-12-02 11:24:53 UTC  CROP  P27 P27_c01.jpg scan_box=1129,1094,1609,1234 size=700x204
2026-12-02 11:24:53 UTC  CROP  P27 P27_c02.jpg scan_box=916,1565,1357,1701 size=700x216
2026-12-02 11:24:53 UTC  CROP  P28 P28_c01.jpg scan_box=852,2017,1309,2122 size=700x161
2026-12-02 11:24:53 UTC  CROP  P29 P29_c01.jpg scan_box=1385,2081,1638,2141 size=700x166
2026-12-02 11:24:53 UTC  CROP  P30 P30_c01.jpg scan_box=461,2098,571,2151 size=700x337
2026-12-02 11:24:54 UTC  CROP  P31 P31_c01.jpg scan_box=571,2096,878,2151 size=700x125
2026-12-02 11:24:54 UTC  CROP  P32 P32_c01.jpg scan_box=1404,2098,1621,2151 size=700x171
2026-12-02 11:24:54 UTC  CROP  P33 P33_c01.jpg scan_box=898,38,1428,199 size=700x213 on=G01
2026-12-02 11:24:54 UTC  CROP  P34 P34_c01.jpg scan_box=895,188,1388,304 size=700x165 on=G01
2026-12-02 11:24:54 UTC  CROP  P35 P35_c01.jpg scan_box=17,315,203,659 size=378x700 on=M01
2026-12-02 11:25:23 UTC  CROP  P29 P29_c02.jpg scan_box=1305,2028,1627,2097 size=700x150
2026-12-02 11:25:23 UTC  CROP  P31 P31_c02.jpg scan_box=365,2103,629,2152 size=700x130
2026-12-02 11:27:35 UTC  READINGS  places=24 letters=48 seen_sha256=7277ed1b4449b2575080c4a1c83a85535ec81db3fe17d49c9f4d7361e89820d1
2026-12-02 11:29:45 UTC  CROP  X01 X01_c01.jpg scan_box=614,502,853,569 size=700x196 on=G02
2026-12-02 11:32:00 UTC  APPLY  places=24 changed=7 page_sha256=2525865d0d57f88552409bbaa99929a57396752bc68f00be895ce07ed3eba173 answers_sha256=d8658fbc860d2c3569533d1645d4dddaf61c1bb85c85dd65f96a7390a05168d7 unknown_commands=0
2026-12-02 11:32:00 UTC  DONE  all conditions hold
2026-12-02 12:01:18 UTC  DONE  all conditions hold
```
