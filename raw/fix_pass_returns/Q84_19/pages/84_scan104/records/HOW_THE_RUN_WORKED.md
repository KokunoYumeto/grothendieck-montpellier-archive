# How the run worked: Q84_19_84_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_19_84_104

Page: cote 84, scan 104. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:08 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=16
2026-12-02 11:46:35 UTC  CROP  P02 P02_c01.jpg scan_box=214,161,296,242 size=700x691
2026-12-02 11:46:36 UTC  CROP  P03 P03_c01.jpg scan_box=1524,145,1653,249 size=700x564
2026-12-02 11:46:36 UTC  CROP  P04 P04_c01.jpg scan_box=1374,240,1510,320 size=700x412
2026-12-02 11:46:36 UTC  CROP  P05 P05_c01.jpg scan_box=143,310,367,446 size=700x425 on=page.jpg
2026-12-02 11:46:36 UTC  CROP  P06 P06_c01.jpg scan_box=1099,576,1230,659 size=700x444
2026-12-02 11:46:37 UTC  CROP  P07 P07_c01.jpg scan_box=1351,554,1527,698 size=700x573 on=page.jpg
2026-12-02 11:46:37 UTC  CROP  P08 P08_c01.jpg scan_box=472,771,605,865 size=700x495
2026-12-02 11:46:37 UTC  CROP  P10 P10_c01.jpg scan_box=992,1182,1202,1282 size=700x333
2026-12-02 11:46:37 UTC  CROP  P10 P10_c02.jpg scan_box=1269,1173,1430,1258 size=700x370
2026-12-02 11:46:38 UTC  CROP  P11 P11_c01.jpg scan_box=553,1464,779,1568 size=700x322
2026-12-02 11:46:38 UTC  CROP  P11 P11_c02.jpg scan_box=651,1526,963,1631 size=700x236
2026-12-02 11:46:38 UTC  CROP  P14 P14_c01.jpg scan_box=782,1991,996,2117 size=700x412
2026-12-02 11:46:38 UTC  CROP  P15 P15_c01.jpg scan_box=1266,2111,1666,2199 size=700x154
2026-12-02 11:46:39 UTC  CROP  P16 P16_c01.jpg scan_box=530,2273,811,2359 size=700x214
2026-12-02 11:46:39 UTC  CROP  P16 P16_c02.jpg scan_box=866,2249,1132,2360 size=700x292
2026-12-02 11:46:39 UTC  CROP  P17 P17_c01.jpg scan_box=1242,2008,1663,2149 size=700x234 on=G04
2026-12-02 11:46:40 UTC  CROP  P18 P18_c01.jpg scan_box=1190,2224,1670,2362 size=700x201 on=G04
2026-12-02 11:46:40 UTC  CROP  X01 X01_c01.jpg scan_box=799,991,976,1087 size=700x380 on=G02
2026-12-02 11:48:14 UTC  CROP  P15 P15_c02.jpg scan_box=1463,2121,1671,2187 size=700x222
2026-12-02 11:48:14 UTC  CROP  P17 P17_c02.jpg scan_box=1260,2087,1526,2148 size=700x161 on=G04
2026-12-02 11:48:14 UTC  CROP  P18 P18_c02.jpg scan_box=1398,2258,1593,2316 size=700x208 on=G04
2026-12-02 11:49:03 UTC  READINGS  places=15 letters=25 seen_sha256=43201d80f115e8ae5afe6d67d9450236cb5dbaca296ed3d816bc9217098557c7
2026-12-02 11:51:58 UTC  APPLY  places=15 changed=9 page_sha256=2c15fe152492dd794770337e68b8e66a01e8a4a96553abb3ddc6bfedd894580a answers_sha256=679d115fc46f4eb1863b7aa22a6a2c9102a1a81993527c4b221ea97121f98ded unknown_commands=0
2026-12-02 11:51:58 UTC  DONE  all conditions hold
2026-12-02 12:16:22 UTC  APPLY  places=15 changed=9 page_sha256=2c15fe152492dd794770337e68b8e66a01e8a4a96553abb3ddc6bfedd894580a answers_sha256=21b909acccfac689c0960494c317a8340be81d8dcfd45f3fa7e06d9aeb026dcf unknown_commands=0
2026-12-02 12:16:22 UTC  DONE  all conditions hold
2026-12-02 12:17:45 UTC  DONE  all conditions hold
```
