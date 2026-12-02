# How the run worked: Q14_15_14_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_15_14_108

Page: cote 14, scan 108. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:52 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=18
2026-12-02 12:38:28 UTC  CROP  P01 P01_c01.jpg scan_box=363,154,665,247 size=700x216
2026-12-02 12:38:28 UTC  CROP  P03 P03_c01.jpg scan_box=385,273,715,357 size=700x178
2026-12-02 12:38:29 UTC  CROP  P03 P03_c02.jpg scan_box=976,276,1252,379 size=700x261
2026-12-02 12:38:29 UTC  CROP  P04 P04_c01.jpg scan_box=391,399,570,464 size=700x254
2026-12-02 12:38:29 UTC  CROP  P07 P07_c01.jpg scan_box=990,559,1369,679 size=700x222
2026-12-02 12:38:29 UTC  CROP  P07 P07_c02.jpg scan_box=1372,562,1658,658 size=700x235
2026-12-02 12:38:29 UTC  CROP  P10 P10_c01.jpg scan_box=1027,800,1569,858 size=700x75
2026-12-02 12:38:30 UTC  CROP  P12 P12_c01.jpg scan_box=1432,1028,1663,1133 size=700x318
2026-12-02 12:38:30 UTC  CROP  P13 P13_c01.jpg scan_box=1108,1140,1240,1207 size=700x355
2026-12-02 12:38:30 UTC  CROP  P16 P16_c01.jpg scan_box=381,1605,597,1765 size=700x519
2026-12-02 12:38:30 UTC  CROP  P17 P17_c01.jpg scan_box=394,1806,761,1974 size=700x320
2026-12-02 12:38:31 UTC  CROP  P17 P17_c02.jpg scan_box=683,1997,978,2063 size=700x157
2026-12-02 12:38:31 UTC  CROP  P18 P18_c01.jpg scan_box=280,2048,360,2132 size=667x700
2026-12-02 12:38:31 UTC  CROP  P19 P19_c01.jpg scan_box=590,693,911,849 size=700x340
2026-12-02 12:39:26 UTC  READINGS  places=11 letters=22 seen_sha256=e9a3b4062394cf22e47a02505165b5a64d06f73e9c3c3a1eeaac0e7a4b328cfb
2026-12-02 12:41:09 UTC  APPLY  places=11 changed=4 page_sha256=5d828e84640a7ecbd36c7e89d1401b3e2793f4626fa8df5c1fb0276e34e7c9c9 answers_sha256=c228d93dc225766b04673f8c99d65cdcaa20bc9a0ddc70cf1db7a5ba73fd153a unknown_commands=0
2026-12-02 12:41:10 UTC  DONE  all conditions hold
2026-12-02 12:56:36 UTC  APPLY  places=11 changed=4 page_sha256=5d828e84640a7ecbd36c7e89d1401b3e2793f4626fa8df5c1fb0276e34e7c9c9 answers_sha256=268f537ddbc00d1d3804b14ac67abd26372497d0a3fc480b1d521f09ffbb15f6 unknown_commands=0
2026-12-02 12:56:36 UTC  DONE  all conditions hold
2026-12-02 12:58:55 UTC  DONE  all conditions hold
```
