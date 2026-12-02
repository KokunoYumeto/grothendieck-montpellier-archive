# How the run worked: Q149s_02_149_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_02_149_034

Page: cote 149, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:54:26 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=10
2026-12-02 15:55:23 UTC  CROP  P02 P02_c01.jpg scan_box=971,276,1203,357 size=700x244
2026-12-02 15:55:23 UTC  CROP  P03 P03_c01.jpg scan_box=1359,215,1620,323 size=700x290
2026-12-02 15:55:23 UTC  CROP  P04 P04_c01.jpg scan_box=1195,421,1647,563 size=700x220
2026-12-02 15:55:23 UTC  CROP  P05 P05_c01.jpg scan_box=1014,586,1405,689 size=700x184
2026-12-02 15:55:23 UTC  CROP  P05 P05_c02.jpg scan_box=1426,574,1596,656 size=700x338
2026-12-02 15:55:24 UTC  CROP  P06 P06_c01.jpg scan_box=1068,706,1429,830 size=700x240
2026-12-02 15:55:24 UTC  CROP  P06 P06_c02.jpg scan_box=1419,712,1638,801 size=700x284
2026-12-02 15:55:24 UTC  CROP  P09 P09_c01.jpg scan_box=1245,1766,1441,1845 size=700x282
2026-12-02 15:56:16 UTC  READINGS  places=7 letters=13 seen_sha256=34b5610057071f9d18e18ef44d5c26f8f015eff8d5ac9f531dd767b51a7f657b
2026-12-02 15:57:02 UTC  APPLY  places=7 changed=0 page_sha256=0d58e3e92abae99e77e1f701ecf7513a6846620e017f477af23f81796fa56e61 answers_sha256=f574a9d0b3722abcb03be938dd301cc61c74a3decddf61d0abb73a1250ec062b unknown_commands=0
2026-12-02 15:57:02 UTC  DONE  all conditions hold
```
