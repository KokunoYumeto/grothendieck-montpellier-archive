# How the run worked: Q156x4s_01_156-4_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_01_156-4_017

Page: cote 156-4, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 16:05:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:35 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=22
2026-12-02 15:58:46 UTC  CROP  P05 P05_c01.jpg scan_box=275,453,573,560 size=700x251
2026-12-02 15:58:46 UTC  CROP  P07 P07_c01.jpg scan_box=1042,630,1224,802 size=700x662
2026-12-02 15:58:47 UTC  CROP  P08 P08_c01.jpg scan_box=265,828,417,939 size=700x511
2026-12-02 15:58:47 UTC  CROP  P09 P09_c01.jpg scan_box=659,920,813,1020 size=700x455
2026-12-02 15:58:47 UTC  CROP  P10 P10_c01.jpg scan_box=225,1029,810,1240 size=700x252
2026-12-02 15:58:47 UTC  CROP  P11 P11_c01.jpg scan_box=1059,1011,1327,1135 size=700x324
2026-12-02 15:58:47 UTC  CROP  P12 P12_c01.jpg scan_box=763,1171,901,1269 size=700x497
2026-12-02 15:58:47 UTC  CROP  P16 P16_c01.jpg scan_box=394,1492,932,1649 size=700x204
2026-12-02 15:58:48 UTC  CROP  P16 P16_c02.jpg scan_box=1202,1489,1648,1643 size=700x242
2026-12-02 15:58:48 UTC  CROP  P19 P19_c01.jpg scan_box=780,2047,1081,2144 size=700x226
2026-12-02 15:58:48 UTC  CROP  P19 P19_c02.jpg scan_box=1075,2011,1672,2158 size=700x172
2026-12-02 15:58:48 UTC  CROP  P21 P21_c01.jpg scan_box=1192,2266,1455,2339 size=700x194 on=G05
2026-12-02 16:00:51 UTC  CROP  P23 P23_c01.jpg scan_box=0,67,423,654 size=504x700 on=page.jpg
2026-12-02 16:00:52 UTC  CROP  P23 P23_c02.jpg scan_box=0,1080,415,1678 size=486x700 on=page.jpg
2026-12-02 16:00:52 UTC  CROP  P23 P23_c03.jpg scan_box=0,1530,451,2157 size=504x700 on=page.jpg
2026-12-02 16:01:59 UTC  READINGS  places=11 letters=17 seen_sha256=91deb15759db777041546df468f5a1dfd831e1669e95c5a3c042bb05b2df53fc
2026-12-02 16:05:08 UTC  APPLY  places=11 changed=5 page_sha256=03693a6c9703cbea4a10950a3679bb9c77a9f132514124eef6a777549f69aa64 answers_sha256=6191a5cfd39b5a21c85fa982d68d5eeb91bf4109668a0fd5998200bd9c5678c5 unknown_commands=0
2026-12-02 16:05:09 UTC  DONE  all conditions hold
```
