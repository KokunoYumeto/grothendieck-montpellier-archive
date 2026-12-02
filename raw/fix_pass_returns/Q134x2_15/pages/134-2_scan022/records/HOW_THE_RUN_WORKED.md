# How the run worked: Q134x2_15_134-2_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_15_134-2_022

Page: cote 134-2, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: P25 (none (page)), P17 (none (G07 x1.00)).

## The log

```
2026-12-02 08:23:06 UTC  PLACES  places=11 pictures=8 his=0 placed_by_map=24
2026-12-02 08:24:37 UTC  CROP  P03 P03_c01.jpg scan_box=577,270,697,326 size=700x327
2026-12-02 08:24:37 UTC  CROP  P09 P09_c01.jpg scan_box=1358,894,1556,965 size=700x251
2026-12-02 08:24:37 UTC  CROP  P10 P10_c01.jpg scan_box=206,937,494,993 size=700x136
2026-12-02 08:24:37 UTC  CROP  P11 P11_c01.jpg scan_box=415,1010,485,1061 size=700x510
2026-12-02 08:24:37 UTC  CROP  P12 P12_c01.jpg scan_box=1544,1074,1684,1131 size=700x285 on=page.jpg
2026-12-02 08:24:38 UTC  CROP  P13 P13_c01.jpg scan_box=451,1123,529,1167 size=700x395
2026-12-02 08:24:38 UTC  CROP  P14 P14_c01.jpg scan_box=873,1118,949,1176 size=700x534
2026-12-02 08:24:38 UTC  CROP  P18 P18_c01.jpg scan_box=1533,1737,1606,1795 size=700x556
2026-12-02 08:24:38 UTC  CROP  P19 P19_c01.jpg scan_box=397,1780,528,1837 size=700x305
2026-12-02 08:24:38 UTC  CROP  P20 P20_c01.jpg scan_box=880,1768,1038,1842 size=700x328
2026-12-02 08:24:38 UTC  CROP  P21 P21_c01.jpg scan_box=128,1908,244,1976 size=700x410
2026-12-02 08:26:43 UTC  READINGS  places=11 letters=11 seen_sha256=de86e4e069b0475b33d38f0ca0b93af4dc28a628a792b6a8740b4aef2be7d31c
2026-12-02 08:28:23 UTC  CROP  P21 P21_c02.jpg scan_box=801,1839,859,1890 size=700x616
2026-12-02 08:28:23 UTC  CROP  X02 X02_c01.jpg scan_box=612,2173,848,2237 size=700x190 on=G08
2026-12-02 08:30:38 UTC  APPLY  places=11 changed=10 page_sha256=2d889cf0217a1d4820a2dc95d8072ddd25013a18b5b4d436210e0008332b436b answers_sha256=003fd7ba782e5995f05abff3f566303d4ca68188c7b8f5609c44fcd7e6476589 unknown_commands=0
2026-12-02 08:30:38 UTC  DONE  all conditions hold
2026-12-02 08:53:40 UTC  APPLY  places=11 changed=10 page_sha256=7adf4830d8c545807cef67d03ce411d5b86fe2705dfc27356e669966b2969fc8 answers_sha256=003fd7ba782e5995f05abff3f566303d4ca68188c7b8f5609c44fcd7e6476589 unknown_commands=0
2026-12-02 08:53:40 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
