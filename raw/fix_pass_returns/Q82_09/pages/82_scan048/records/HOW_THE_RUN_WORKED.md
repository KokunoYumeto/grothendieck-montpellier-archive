# How the run worked: Q82_09_82_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_09_82_048

Page: cote 82, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 12:42:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:23 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=18
2026-12-02 12:12:30 UTC  CROP  P01 P01_c01.jpg scan_box=915,118,1011,223 size=640x700
2026-12-02 12:12:30 UTC  CROP  P02 P02_c01.jpg scan_box=587,349,659,418 size=700x671
2026-12-02 12:12:30 UTC  CROP  P03 P03_c01.jpg scan_box=643,619,988,743 size=700x252
2026-12-02 12:12:31 UTC  CROP  P04 P04_c01.jpg scan_box=1143,750,1634,873 size=700x175
2026-12-02 12:12:31 UTC  CROP  P05 P05_c01.jpg scan_box=680,892,1010,973 size=700x172
2026-12-02 12:12:31 UTC  CROP  P06 P06_c01.jpg scan_box=309,1099,890,1209 size=700x133
2026-12-02 12:12:31 UTC  CROP  P07 P07_c01.jpg scan_box=592,1306,981,1425 size=700x214
2026-12-02 12:12:32 UTC  CROP  P08 P08_c01.jpg scan_box=250,1517,445,1620 size=700x370
2026-12-02 12:12:32 UTC  CROP  P09 P09_c01.jpg scan_box=494,1669,746,1742 size=700x203
2026-12-02 12:12:32 UTC  CROP  P10 P10_c01.jpg scan_box=397,1757,597,1842 size=700x298
2026-12-02 12:12:32 UTC  CROP  P11 P11_c01.jpg scan_box=302,1858,582,1939 size=700x202
2026-12-02 12:12:32 UTC  CROP  P12 P12_c01.jpg scan_box=1105,1843,1547,1928 size=700x135
2026-12-02 12:12:33 UTC  CROP  P15 P15_c01.jpg scan_box=600,2110,672,2167 size=700x554 on=G06
2026-12-02 12:12:33 UTC  CROP  P16 P16_c01.jpg scan_box=561,2246,759,2313 size=700x237 on=G07
2026-12-02 12:12:33 UTC  CROP  P17 P17_c01.jpg scan_box=861,2042,1283,2198 size=700x259
2026-12-02 12:12:33 UTC  CROP  P18 P18_c01.jpg scan_box=1106,2036,1284,2199 size=700x641 on=G06
2026-12-02 12:12:33 UTC  CROP  P19 P19_c01.jpg scan_box=1188,1897,1687,2356 size=700x644
2026-12-02 12:12:34 UTC  CROP  P20 P20_c01.jpg scan_box=16,2231,157,2356 size=700x621
2026-12-02 12:14:12 UTC  READINGS  places=20 letters=40 seen_sha256=3529582eaf8db24807515aad78039891fc5931daaf0993e5299a5e08d95b476f
2026-12-02 12:16:05 UTC  CROP  P01 P01_c02.jpg scan_box=763,125,861,232 size=641x700
2026-12-02 12:16:05 UTC  CROP  P08 P08_c02.jpg scan_box=250,1512,505,1631 size=700x327 on=G05
2026-12-02 12:16:05 UTC  CROP  P12 P12_c02.jpg scan_box=1265,1845,1532,1930 size=700x223
2026-12-02 12:16:05 UTC  CROP  P20 P20_c02.jpg scan_box=599,2053,811,2293 size=618x700 on=G06
2026-12-02 12:16:06 UTC  CROP  P19 P19_c02.jpg scan_box=1441,2078,1679,2304 size=700x665
2026-12-02 12:16:06 UTC  CROP  X01 X01_c01.jpg scan_box=393,1748,988,1844 size=700x113 on=G05
2026-12-02 12:17:39 UTC  CROP  X02 X02_c01.jpg scan_box=390,233,470,318 size=659x700 on=G01
2026-12-02 12:19:46 UTC  APPLY  places=20 changed=8 page_sha256=427b1eb758edbebd2efd1a55e2ef9584f43ecb9f065d58842a31984a48b6e1a8 answers_sha256=7e62c26ee2e86209098d374035fbe9a5514a616141116aea136297229f98695a unknown_commands=0
2026-12-02 12:19:46 UTC  DONE  all conditions hold
2026-12-02 12:42:28 UTC  DONE  all conditions hold
```
