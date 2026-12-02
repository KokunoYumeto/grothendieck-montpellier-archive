# How the run worked: Q120s_01_120_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q120s_01_120_005

Page: cote 120, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:27 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=21
2026-12-02 15:53:57 UTC  CROP  P03 P03_c01.jpg scan_box=269,303,765,395 size=700x130
2026-12-02 15:53:58 UTC  CROP  P05 P05_c01.jpg scan_box=556,368,777,487 size=700x377
2026-12-02 15:53:58 UTC  CROP  P08 P08_c01.jpg scan_box=1085,545,1628,636 size=700x117
2026-12-02 15:53:58 UTC  CROP  P09 P09_c01.jpg scan_box=1211,790,1338,888 size=700x540
2026-12-02 15:53:58 UTC  CROP  P09 P09_c02.jpg scan_box=432,780,774,875 size=700x194
2026-12-02 15:53:58 UTC  CROP  P10 P10_c01.jpg scan_box=926,867,1038,924 size=700x356 on=G03
2026-12-02 15:53:58 UTC  CROP  P11 P11_c01.jpg scan_box=811,897,1244,1023 size=700x204
2026-12-02 15:53:59 UTC  CROP  P11 P11_c02.jpg scan_box=1030,1006,1669,1193 size=700x205
2026-12-02 15:53:59 UTC  CROP  P14 P14_c01.jpg scan_box=426,1243,663,1331 size=700x260
2026-12-02 15:53:59 UTC  CROP  P15 P15_c01.jpg scan_box=885,1431,1190,1517 size=700x197
2026-12-02 15:53:59 UTC  CROP  P16 P16_c01.jpg scan_box=494,1662,635,1855 size=511x700
2026-12-02 15:54:53 UTC  CROP  P16 P16_c02.jpg scan_box=1080,1684,1210,1768 size=700x452
2026-12-02 15:54:53 UTC  CROP  P22 P22_c01.jpg scan_box=1116,992,1671,1193 size=700x254 on=G03
2026-12-02 15:54:53 UTC  CROP  P14 P14_c02.jpg scan_box=1319,1238,1606,1332 size=700x229
2026-12-02 15:55:34 UTC  READINGS  places=9 letters=11 seen_sha256=346c9178da569bb0aca5741e483b0d4bf15ffa23f27a0f913c5139f139e4d9e3
2026-12-02 15:56:11 UTC  CROP  P16 P16_c03.jpg scan_box=683,1680,1051,1772 size=700x175
2026-12-02 15:58:05 UTC  CROP  X01 X01_c01.jpg scan_box=581,594,787,674 size=700x272 on=G02
2026-12-02 15:59:24 UTC  APPLY  places=9 changed=3 page_sha256=5194f3c72a4a96568434960ac4f886a9a5ecde851deb18cb8e1c955f0763f860 answers_sha256=28bf00b1ef3887488f2cecc2982aa9d9f56b9e93549941aa637bedb212aefbb7 unknown_commands=0
2026-12-02 15:59:24 UTC  DONE  all conditions hold
```
