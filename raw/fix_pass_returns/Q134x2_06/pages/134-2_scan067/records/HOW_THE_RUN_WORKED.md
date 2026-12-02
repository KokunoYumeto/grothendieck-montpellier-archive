# How the run worked: Q134x2_06_134-2_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_06_134-2_067

Page: cote 134-2, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 13:45:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:22:12 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=16
2026-12-02 13:22:57 UTC  CROP  P07 P07_c01.jpg scan_box=1417,1761,1492,1830 size=700x644
2026-12-02 13:22:57 UTC  CROP  P10 P10_c01.jpg scan_box=908,2107,1011,2167 size=700x408
2026-12-02 13:22:57 UTC  CROP  P11 P11_c01.jpg scan_box=275,2241,360,2302 size=700x502
2026-12-02 13:22:58 UTC  CROP  P12 P12_c01.jpg scan_box=998,2208,1281,2287 size=700x195
2026-12-02 13:22:58 UTC  CROP  P13 P13_c01.jpg scan_box=1537,2203,1636,2291 size=700x622
2026-12-02 13:22:58 UTC  CROP  P15 P15_c01.jpg scan_box=420,2288,525,2344 size=700x373
2026-12-02 13:22:58 UTC  CROP  P16 P16_c01.jpg scan_box=539,2286,740,2344 size=700x202
2026-12-02 13:22:58 UTC  CROP  X01 X01_c01.jpg scan_box=640,254,761,318 size=700x370 on=G01
2026-12-02 13:22:59 UTC  CROP  X02 X02_c01.jpg scan_box=835,843,975,915 size=700x360 on=G02
2026-12-02 13:24:05 UTC  READINGS  places=8 letters=16 seen_sha256=c7a428c9d279c5453b9f837293bd598240f1c8b09edbb9e43374d66c95bd7c2e
2026-12-02 13:24:57 UTC  CROP  X01 X01_c02.jpg scan_box=807,705,1175,788 size=700x158 on=page.jpg
2026-12-02 13:26:37 UTC  APPLY  places=8 changed=3 page_sha256=ac2e39eb8401f086da861f4e01dcb971cbdb4ab364f1defa3fd0af969b128c4b answers_sha256=c5d1ba8f6153ca21086225028a00509acf36e6667fe59a7634af85d6d1965baf unknown_commands=0
2026-12-02 13:26:37 UTC  DONE  all conditions hold
2026-12-02 13:45:18 UTC  DONE  all conditions hold
```
