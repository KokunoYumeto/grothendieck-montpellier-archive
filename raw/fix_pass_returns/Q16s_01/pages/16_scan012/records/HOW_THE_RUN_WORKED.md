# How the run worked: Q16s_01_16_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_01_16_012

Page: cote 16, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:08 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=17
2026-12-02 15:53:13 UTC  CROP  X01 X01_c01.jpg scan_box=1113,151,1233,207 size=700x327 on=G01
2026-12-02 15:53:13 UTC  CROP  X02 X02_c01.jpg scan_box=268,622,416,684 size=700x293 on=G02
2026-12-02 15:53:13 UTC  CROP  X02 X02_c02.jpg scan_box=614,612,739,701 size=700x498 on=G02
2026-12-02 15:53:13 UTC  CROP  P05 P05_c01.jpg scan_box=976,359,1104,434 size=700x410
2026-12-02 15:53:13 UTC  CROP  P08 P08_c01.jpg scan_box=815,741,1001,828 size=700x327
2026-12-02 15:53:14 UTC  CROP  P13 P13_c01.jpg scan_box=603,1409,1018,1543 size=700x226
2026-12-02 15:53:14 UTC  CROP  P14 P14_c01.jpg scan_box=1069,1614,1279,1718 size=700x347
2026-12-02 15:53:14 UTC  CROP  P16 P16_c01.jpg scan_box=732,1989,924,2077 size=700x321
2026-12-02 15:53:14 UTC  CROP  P17 P17_c01.jpg scan_box=1161,2027,1528,2126 size=700x189
2026-12-02 15:53:49 UTC  READINGS  places=7 letters=8 seen_sha256=74319f19007e2da63f63874b66b67df2f4f46ec129b529bff3c20e7cbe013ef8
2026-12-02 15:55:39 UTC  APPLY  places=7 changed=6 page_sha256=a9a95f28e551c7c796278afc5cc4e4e14f276732027f4622c664789d95019776 answers_sha256=be633f173ebb29263b3c1d7203d32e1aa526754390abb0e90a9594e41ede72a2 unknown_commands=0
2026-12-02 15:55:39 UTC  DONE  all conditions hold
```
