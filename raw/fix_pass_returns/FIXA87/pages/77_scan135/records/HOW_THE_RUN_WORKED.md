# How the run worked: FIXA87_77_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA87_77_135

Page: cote 77, scan 135. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:45:19 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=0
2026-12-01 10:45:39 UTC  CROP  P01 P01_c01.jpg scan_box=819,79,1130,173 size=700x212
2026-12-01 10:45:40 UTC  CROP  P02 P02_c01.jpg scan_box=438,183,738,263 size=700x187
2026-12-01 10:45:40 UTC  CROP  P04 P04_c01.jpg scan_box=1260,152,1670,216 size=700x109
2026-12-01 10:45:40 UTC  CROP  P06 P06_c01.jpg scan_box=292,390,588,499 size=700x258
2026-12-01 10:45:40 UTC  CROP  P06 P06_c02.jpg scan_box=610,387,916,495 size=700x247
2026-12-01 10:45:48 UTC  CROP  P07 P07_c01.jpg scan_box=1568,424,1677,493 size=700x443
2026-12-01 10:45:48 UTC  CROP  P07 P07_c02.jpg scan_box=280,525,411,617 size=700x492
2026-12-01 10:45:48 UTC  CROP  P08 P08_c01.jpg scan_box=1524,534,1671,609 size=700x357
2026-12-01 10:45:48 UTC  CROP  P08 P08_c02.jpg scan_box=286,632,391,719 size=700x580 on=G02
2026-12-01 10:45:48 UTC  CROP  P11 P11_c01.jpg scan_box=311,855,594,947 size=700x228 on=G03
2026-12-01 10:45:48 UTC  CROP  P12 P12_c01.jpg scan_box=459,975,983,1075 size=700x134 on=page.jpg
2026-12-01 10:45:58 UTC  CROP  P12 P12_c02.jpg scan_box=695,1047,1575,1183 size=700x108 on=page.jpg
2026-12-01 10:45:58 UTC  CROP  P11 P11_c02.jpg scan_box=1228,722,1614,798 size=700x138
2026-12-01 10:45:58 UTC  CROP  P13 P13_c01.jpg scan_box=722,1337,1165,1417 size=700x126 on=G05
2026-12-01 10:45:59 UTC  CROP  P13 P13_c02.jpg scan_box=1192,1337,1685,1441 size=700x148 on=G05
2026-12-01 10:45:59 UTC  CROP  P14 P14_c01.jpg scan_box=853,1429,1672,1518 size=700x76
2026-12-01 10:46:05 UTC  CROP  P15 P15_c01.jpg scan_box=267,2114,911,2250 size=700x148 on=page.jpg
2026-12-01 10:46:06 UTC  CROP  P15 P15_c02.jpg scan_box=883,2114,1639,2250 size=700x126 on=page.jpg
2026-12-01 10:46:06 UTC  CROP  P15 P15_c03.jpg scan_box=251,2238,971,2326 size=700x86 on=page.jpg
2026-12-01 10:46:06 UTC  CROP  P15 P15_c04.jpg scan_box=919,2238,1671,2326 size=700x82 on=page.jpg
2026-12-01 10:46:06 UTC  CROP  P11 P11_c03.jpg scan_box=953,766,1515,841 size=700x93 on=G03
2026-12-01 10:46:06 UTC  CROP  P12 P12_c03.jpg scan_box=255,983,756,1183 size=700x279 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P14 P14_c02.jpg scan_box=263,1466,1003,1715 size=700x236 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P14 P14_c03.jpg scan_box=971,1454,1655,1723 size=700x275 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P15 P15_c05.jpg scan_box=267,1850,959,2114 size=700x267 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P15 P15_c06.jpg scan_box=947,1846,1651,2114 size=700x266 on=page.jpg
2026-12-01 10:46:13 UTC  CROP  P12 P12_c04.jpg scan_box=1163,983,1587,1063 size=700x132 on=page.jpg
2026-12-01 10:46:39 UTC  READINGS  places=15 letters=23 seen_sha256=5725b09fe7f0843ee32799f0fb4481eebcf9ece37e112815f14e21bc4ca52cdc
2026-12-01 10:46:51 UTC  CROP  P14 P14_c04.jpg scan_box=829,1431,1003,1499 size=700x274
2026-12-01 10:46:51 UTC  CROP  P05 P05_c01.jpg scan_box=645,257,902,363 size=700x289
2026-12-01 10:46:51 UTC  CROP  P03 P03_c01.jpg scan_box=797,196,913,246 size=700x302
2026-12-01 10:46:51 UTC  CROP  P15 P15_c07.jpg scan_box=267,1978,444,2090 size=700x443 on=page.jpg
2026-12-01 10:46:52 UTC  CROP  P14 P14_c05.jpg scan_box=519,1530,907,1586 size=700x101
2026-12-01 10:47:09 UTC  CROP  P15 P15_c08.jpg scan_box=1191,1994,1631,2098 size=700x165 on=page.jpg
2026-12-01 10:47:09 UTC  CROP  P11 P11_c04.jpg scan_box=1135,770,1492,835 size=700x127 on=G03
2026-12-01 10:47:44 UTC  APPLY  places=15 changed=5 page_sha256=7aad2778b682ec96e3d6e3db939d12c1471400d5e1610325138ea61b22fe9981 answers_sha256=f63455afd20f3780b79cff290e66d64761553629296f1c027f1bcc8f177f0127 unknown_commands=0
2026-12-01 10:48:01 UTC  APPLY  places=15 changed=5 page_sha256=7aad2778b682ec96e3d6e3db939d12c1471400d5e1610325138ea61b22fe9981 answers_sha256=cdfd100e88f86b286cbe847aae4c61c95156462f1341a8103ea6d38f212d1ee3 unknown_commands=0
2026-12-01 10:48:03 UTC  DONE  all conditions hold
2026-12-01 11:19:24 UTC  DONE  all conditions hold
```
