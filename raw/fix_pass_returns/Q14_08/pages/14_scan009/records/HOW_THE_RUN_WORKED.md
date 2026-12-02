# How the run worked: Q14_08_14_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_08_14_009

Page: cote 14, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:57 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=22
2026-12-02 09:11:21 UTC  CROP  P01 P01_c01.jpg scan_box=368,87,889,188 size=700x136
2026-12-02 09:11:22 UTC  CROP  P03 P03_c01.jpg scan_box=585,339,693,401 size=700x402
2026-12-02 09:11:22 UTC  CROP  P04 P04_c01.jpg scan_box=1188,309,1405,376 size=700x216
2026-12-02 09:11:22 UTC  CROP  P05 P05_c01.jpg scan_box=716,429,946,494 size=700x198
2026-12-02 09:11:22 UTC  CROP  P06 P06_c01.jpg scan_box=538,546,746,619 size=700x246
2026-12-02 09:11:22 UTC  CROP  P09 P09_c01.jpg scan_box=286,867,571,939 size=700x177
2026-12-02 09:11:22 UTC  CROP  P10 P10_c01.jpg scan_box=573,1007,630,1065 size=688x700
2026-12-02 09:11:23 UTC  CROP  P11 P11_c01.jpg scan_box=427,1098,1002,1197 size=700x121
2026-12-02 09:11:23 UTC  CROP  P14 P14_c01.jpg scan_box=448,1473,511,1529 size=700x622
2026-12-02 09:11:23 UTC  CROP  P15 P15_c01.jpg scan_box=1103,1489,1239,1567 size=700x401
2026-12-02 09:11:23 UTC  CROP  P16 P16_c01.jpg scan_box=1453,1518,1503,1579 size=574x700
2026-12-02 09:11:23 UTC  CROP  P17 P17_c01.jpg scan_box=728,1598,806,1664 size=700x592
2026-12-02 09:11:24 UTC  CROP  P18 P18_c01.jpg scan_box=856,1603,1224,1678 size=700x143
2026-12-02 09:11:24 UTC  CROP  P20 P20_c01.jpg scan_box=988,1787,1037,1838 size=673x700
2026-12-02 09:11:24 UTC  CROP  P21 P21_c01.jpg scan_box=667,1864,827,1965 size=700x442
2026-12-02 09:11:24 UTC  CROP  P21 P21_c02.jpg scan_box=908,1876,1090,1943 size=700x258
2026-12-02 09:11:24 UTC  CROP  P22 P22_c01.jpg scan_box=970,2053,1076,2153 size=700x660
2026-12-02 09:11:25 UTC  CROP  P23 P23_c01.jpg scan_box=49,919,237,1164 size=537x700
2026-12-02 09:12:35 UTC  READINGS  places=20 letters=39 seen_sha256=ca63b3928991140a0fc6b55de2f7bd33baa446cfc374dd8e3b6209377d0a47b4
2026-12-02 09:14:08 UTC  CROP  P21 P21_c03.jpg scan_box=641,1882,703,1947 size=668x700
2026-12-02 09:14:08 UTC  CROP  X01 X01_c01.jpg scan_box=1554,1382,1663,1457 size=700x482 on=G04
2026-12-02 09:16:02 UTC  APPLY  places=20 changed=5 page_sha256=24f483a92dbe6b8f9875155cf62134b65665353710a897bf109a64599ea3f9ed answers_sha256=cde0f5f467cd311cfd1ab23159c4eaaa0b3b7574b81f6dac35fdd0f9b7e92415 unknown_commands=0
2026-12-02 09:16:02 UTC  DONE  all conditions hold
2026-12-02 09:49:05 UTC  APPLY  places=20 changed=5 page_sha256=24f483a92dbe6b8f9875155cf62134b65665353710a897bf109a64599ea3f9ed answers_sha256=f0d978029ba79cf6d35ab80a8652f361343e52985713ebdd991d9dbfd21059bd unknown_commands=0
2026-12-02 09:49:05 UTC  DONE  all conditions hold
2026-12-02 09:54:57 UTC  DONE  all conditions hold
```
