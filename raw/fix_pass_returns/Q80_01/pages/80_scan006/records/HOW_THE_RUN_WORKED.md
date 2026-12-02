# How the run worked: Q80_01_80_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_01_80_006

Page: cote 80, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:16 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=16
2026-12-02 13:14:55 UTC  CROP  P01 P01_c01.jpg scan_box=607,18,860,89 size=700x196
2026-12-02 13:14:56 UTC  CROP  P02 P02_c01.jpg scan_box=664,206,734,283 size=636x700
2026-12-02 13:14:56 UTC  CROP  P02 P02_c02.jpg scan_box=870,258,1189,376 size=700x259
2026-12-02 13:14:56 UTC  CROP  P03 P03_c01.jpg scan_box=303,509,388,636 size=469x700 on=G03
2026-12-02 13:14:56 UTC  CROP  P04 P04_c01.jpg scan_box=823,498,1032,628 size=700x435 on=G03
2026-12-02 13:14:56 UTC  CROP  P05 P05_c01.jpg scan_box=166,651,346,773 size=700x474
2026-12-02 13:14:57 UTC  CROP  P08 P08_c01.jpg scan_box=737,854,1021,985 size=700x323
2026-12-02 13:14:57 UTC  CROP  P08 P08_c02.jpg scan_box=1163,827,1499,1005 size=700x371 on=page.jpg
2026-12-02 13:14:57 UTC  CROP  P09 P09_c01.jpg scan_box=846,1058,1019,1324 size=455x700
2026-12-02 13:14:57 UTC  CROP  P09 P09_c02.jpg scan_box=1166,1069,1367,1181 size=700x390
2026-12-02 13:14:57 UTC  CROP  P10 P10_c01.jpg scan_box=594,1611,878,1734 size=700x303
2026-12-02 13:14:58 UTC  CROP  P10 P10_c02.jpg scan_box=416,1791,979,1911 size=700x149
2026-12-02 13:14:58 UTC  CROP  P11 P11_c01.jpg scan_box=807,1907,913,2015 size=687x700
2026-12-02 13:14:58 UTC  CROP  P12 P12_c01.jpg scan_box=1206,1905,1321,1990 size=700x517
2026-12-02 13:14:58 UTC  CROP  P13 P13_c01.jpg scan_box=166,2008,360,2084 size=700x274
2026-12-02 13:14:58 UTC  CROP  P14 P14_c01.jpg scan_box=530,1974,692,2083 size=700x471
2026-12-02 13:14:59 UTC  CROP  P15 P15_c01.jpg scan_box=1261,1975,1393,2086 size=700x589
2026-12-02 13:14:59 UTC  CROP  P16 P16_c01.jpg scan_box=430,2088,628,2182 size=700x332
2026-12-02 13:14:59 UTC  CROP  P17 P17_c01.jpg scan_box=1284,365,1489,580 size=667x700 on=G02
2026-12-02 13:17:12 UTC  CROP  X01 X01_c01.jpg scan_box=979,642,1107,734 size=700x503 on=G03
2026-12-02 13:17:12 UTC  READINGS  places=15 letters=29 seen_sha256=6894b649279309507ca743233726c15539e5b879de38a7511b41f5b7b46a944f
2026-12-02 13:19:56 UTC  APPLY  places=15 changed=9 page_sha256=afdbffca18bd6e27efe65452d1bb762ad0ee12f7185416fbeec15d9d18614a27 answers_sha256=74be30db1b50df1749a3eb54387c31d2cf064645b32ae79e9117b90ed8dd4cdb unknown_commands=0
2026-12-02 13:19:56 UTC  DONE  all conditions hold
2026-12-02 13:21:15 UTC  APPLY  places=15 changed=9 page_sha256=5618c8745ddbc086418b1460eef44ba336424d70f23bc2e1122cba6f8962b939 answers_sha256=74be30db1b50df1749a3eb54387c31d2cf064645b32ae79e9117b90ed8dd4cdb unknown_commands=0
2026-12-02 13:21:15 UTC  DONE  all conditions hold
2026-12-02 13:27:32 UTC  DONE  all conditions hold
2026-12-02 13:28:43 UTC  DONE  all conditions hold
```
