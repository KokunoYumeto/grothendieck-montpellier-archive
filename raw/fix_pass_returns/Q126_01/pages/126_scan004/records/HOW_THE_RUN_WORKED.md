# How the run worked: Q126_01_126_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_01_126_004

Page: cote 126, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:47 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-02 09:31:28 UTC  CROP  P01 P01_c01.jpg scan_box=884,14,1345,72 size=700x88
2026-12-02 09:31:29 UTC  CROP  P02 P02_c01.jpg scan_box=662,136,727,202 size=689x700
2026-12-02 09:31:29 UTC  CROP  P03 P03_c01.jpg scan_box=248,218,773,318 size=700x133
2026-12-02 09:31:29 UTC  CROP  P03 P03_c02.jpg scan_box=830,218,1173,319 size=700x206
2026-12-02 09:31:29 UTC  CROP  P03 P03_c03.jpg scan_box=1241,219,1675,333 size=700x184
2026-12-02 09:31:29 UTC  CROP  P05 P05_c01.jpg scan_box=287,520,513,632 size=700x347 on=page.jpg
2026-12-02 09:31:29 UTC  CROP  P06 P06_c01.jpg scan_box=830,760,960,827 size=700x361
2026-12-02 09:31:29 UTC  CROP  P08 P08_c01.jpg scan_box=335,933,1590,1043 size=700x61
2026-12-02 09:31:30 UTC  CROP  P10 P10_c01.jpg scan_box=389,1220,1239,1297 size=700x63
2026-12-02 09:31:30 UTC  CROP  P11 P11_c01.jpg scan_box=875,1852,956,1929 size=700x665
2026-12-02 09:31:30 UTC  CROP  P12 P12_c01.jpg scan_box=1014,1847,1116,1930 size=700x570
2026-12-02 09:31:30 UTC  CROP  P13 P13_c01.jpg scan_box=1440,1941,1537,2018 size=700x556
2026-12-02 09:31:30 UTC  CROP  P14 P14_c01.jpg scan_box=880,2025,979,2108 size=700x587
2026-12-02 09:32:31 UTC  READINGS  places=11 letters=22 seen_sha256=971db612f629ac200032fc704dd74b46037f5c37def525d0981d7f9ebf7fbe41
2026-12-02 09:33:07 UTC  CROP  P03 P03_c04.jpg scan_box=1541,244,1626,321 size=700x634
2026-12-02 09:33:07 UTC  CROP  X01 X01_c01.jpg scan_box=248,697,314,1053 size=130x700 on=page.jpg
2026-12-02 09:34:47 UTC  APPLY  places=11 changed=4 page_sha256=808bf1a8aee8887a157faf5aa8b6884fa4c24ae3b652b112bbbcfcb5363f6629 answers_sha256=cc7c64af19584df1d7496e641ee7b2690069ae727ac9e33499c57582a0164ef3 unknown_commands=0
2026-12-02 09:34:47 UTC  DONE  all conditions hold
2026-12-02 09:50:19 UTC  DONE  all conditions hold
```
