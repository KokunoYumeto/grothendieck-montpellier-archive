# How the run worked: Q137_01_137_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_01_137_047

Page: cote 137, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:13 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=22
2026-12-02 08:39:20 UTC  CROP  P01 P01_c01.jpg scan_box=479,36,929,134 size=700x152
2026-12-02 08:39:20 UTC  CROP  P01 P01_c02.jpg scan_box=926,20,1149,115 size=700x298
2026-12-02 08:39:20 UTC  CROP  P02 P02_c01.jpg scan_box=495,119,917,184 size=700x108
2026-12-02 08:39:20 UTC  CROP  P02 P02_c02.jpg scan_box=990,111,1170,198 size=700x338
2026-12-02 08:39:21 UTC  CROP  P03 P03_c01.jpg scan_box=673,169,1107,405 size=700x381
2026-12-02 08:39:21 UTC  CROP  P04 P04_c01.jpg scan_box=1239,416,1332,512 size=678x700
2026-12-02 08:39:21 UTC  CROP  P05 P05_c01.jpg scan_box=293,604,564,735 size=700x338
2026-12-02 08:39:21 UTC  CROP  P06 P06_c01.jpg scan_box=673,747,1057,818 size=700x129
2026-12-02 08:39:21 UTC  CROP  P07 P07_c01.jpg scan_box=267,803,774,910 size=700x148 on=page.jpg
2026-12-02 08:39:21 UTC  CROP  P08 P08_c01.jpg scan_box=974,811,1083,875 size=700x411
2026-12-02 08:39:22 UTC  CROP  P09 P09_c01.jpg scan_box=1303,805,1436,872 size=700x353
2026-12-02 08:39:22 UTC  CROP  P10 P10_c01.jpg scan_box=516,896,636,965 size=700x402
2026-12-02 08:39:22 UTC  CROP  P11 P11_c01.jpg scan_box=1097,893,1194,964 size=700x512
2026-12-02 08:39:22 UTC  CROP  P12 P12_c01.jpg scan_box=1164,874,1267,956 size=700x557
2026-12-02 08:39:22 UTC  CROP  P13 P13_c01.jpg scan_box=438,996,823,1258 size=700x476 on=G03
2026-12-02 08:39:22 UTC  CROP  P13 P13_c02.jpg scan_box=641,1177,1122,1364 size=700x272 on=G04
2026-12-02 08:39:23 UTC  CROP  P17 P17_c01.jpg scan_box=308,1614,403,1685 size=700x523
2026-12-02 08:39:23 UTC  CROP  P20 P20_c01.jpg scan_box=579,2016,744,2085 size=700x293
2026-12-02 08:39:23 UTC  CROP  P21 P21_c01.jpg scan_box=1009,1972,1268,2060 size=700x238
2026-12-02 08:39:23 UTC  CROP  P23 P23_c01.jpg scan_box=51,2002,283,2172 size=700x513
2026-12-02 08:40:24 UTC  READINGS  places=17 letters=33 seen_sha256=b664b0f0fc81ebd50ead79b967eaf63e5b2c3d02aef020e7eccdbd321a3449b5
2026-12-02 08:41:27 UTC  CROP  P23 P23_c02.jpg scan_box=465,2143,526,2205 size=689x700 on=G05
2026-12-02 08:41:27 UTC  CROP  X01 X01_c01.jpg scan_box=878,1610,1086,1680 size=700x236 on=G04
2026-12-02 08:41:27 UTC  CROP  X02 X02_c01.jpg scan_box=680,1901,857,1977 size=700x301 on=G05
2026-12-02 08:41:27 UTC  CROP  X03 X03_c01.jpg scan_box=692,2076,885,2142 size=700x239 on=G05
2026-12-02 08:41:27 UTC  CROP  X04 X04_c01.jpg scan_box=1064,2062,1201,2137 size=700x383 on=G05
2026-12-02 08:42:50 UTC  APPLY  places=17 changed=17 page_sha256=fb609d80385c265d7f3b6c33fd190996e1d0e8af52de9918fe7439297b2dd7e2 answers_sha256=dab1ac7b79427d23f5717950aa416c265fb0327d2c17b4734c74a2629a083e95 unknown_commands=0
2026-12-02 08:42:51 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:43:08 UTC  CROP  X05 X05_c01.jpg scan_box=753,2005,1063,2093 size=700x199 on=G05
2026-12-02 08:43:31 UTC  APPLY  places=17 changed=17 page_sha256=fb609d80385c265d7f3b6c33fd190996e1d0e8af52de9918fe7439297b2dd7e2 answers_sha256=dab1ac7b79427d23f5717950aa416c265fb0327d2c17b4734c74a2629a083e95 unknown_commands=0
2026-12-02 08:43:31 UTC  DONE  all conditions hold
2026-12-02 09:05:45 UTC  DONE  all conditions hold
```
