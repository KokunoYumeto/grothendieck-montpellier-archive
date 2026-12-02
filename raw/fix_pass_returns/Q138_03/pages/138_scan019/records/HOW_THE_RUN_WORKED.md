# How the run worked: Q138_03_138_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_03_138_019

Page: cote 138, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:14:55 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=18
2026-12-02 13:17:44 UTC  CROP  P01 P01_c01.jpg scan_box=11,63,458,311 size=700x388 on=page.jpg
2026-12-02 13:17:44 UTC  CROP  P01 P01_c02.jpg scan_box=507,219,729,308 size=700x281
2026-12-02 13:17:44 UTC  CROP  P03 P03_c01.jpg scan_box=861,288,1406,425 size=700x176
2026-12-02 13:17:44 UTC  CROP  P05 P05_c01.jpg scan_box=190,844,726,1033 size=700x247
2026-12-02 13:17:44 UTC  CROP  P07 P07_c01.jpg scan_box=1132,839,1639,970 size=700x181
2026-12-02 13:17:44 UTC  CROP  P10 P10_c01.jpg scan_box=1241,1282,1449,1394 size=700x377
2026-12-02 13:17:45 UTC  CROP  P10 P10_c02.jpg scan_box=873,1305,1257,1487 size=700x332
2026-12-02 13:17:45 UTC  CROP  P11 P11_c01.jpg scan_box=999,1519,1176,1611 size=700x364
2026-12-02 13:17:45 UTC  CROP  P11 P11_c02.jpg scan_box=1422,1503,1576,1600 size=700x441
2026-12-02 13:17:45 UTC  CROP  P12 P12_c01.jpg scan_box=724,1652,865,1752 size=700x496
2026-12-02 13:17:45 UTC  CROP  P12 P12_c02.jpg scan_box=986,1649,1363,1732 size=700x154
2026-12-02 13:17:45 UTC  CROP  P13 P13_c01.jpg scan_box=1274,1713,1589,1802 size=700x198
2026-12-02 13:17:46 UTC  CROP  P15 P15_c01.jpg scan_box=288,1858,536,1936 size=700x220
2026-12-02 13:17:46 UTC  CROP  P16 P16_c01.jpg scan_box=557,1723,828,1927 size=700x527
2026-12-02 13:17:46 UTC  CROP  P17 P17_c01.jpg scan_box=426,1933,710,2083 size=700x370
2026-12-02 13:17:46 UTC  CROP  P17 P17_c02.jpg scan_box=910,1920,1252,2076 size=700x319
2026-12-02 13:17:46 UTC  CROP  P18 P18_c01.jpg scan_box=797,2138,1386,2237 size=700x118
2026-12-02 13:17:47 UTC  CROP  P18 P18_c02.jpg scan_box=790,2216,1256,2337 size=700x182
2026-12-02 13:17:47 UTC  CROP  P18 P18_c03.jpg scan_box=1234,2198,1677,2354 size=700x247 on=page.jpg
2026-12-02 13:19:31 UTC  CROP  P18 P18_c04.jpg scan_box=1127,2148,1228,2225 size=700x534
2026-12-02 13:19:31 UTC  CROP  P18 P18_c05.jpg scan_box=781,2212,893,2313 size=700x631
2026-12-02 13:21:11 UTC  READINGS  places=12 letters=24 seen_sha256=a7894793ceb38fd25bb030d6923c6fc67ec3c5f24ec7168b6a09e79bf1261d7e
2026-12-02 13:27:05 UTC  APPLY  places=12 changed=2 page_sha256=662474f75043670e134b8f34500be783a5696e79ad650db528f4acba608a5b42 answers_sha256=645a375f16cd47f5fbd37face0dbbb171590b7d0e20e64647737e05125209e81 unknown_commands=0
2026-12-02 13:27:05 UTC  DONE  all conditions hold
2026-12-02 13:29:37 UTC  READINGS  places=12 letters=24 seen_sha256=bcc594f93eacb4e7d4a36a9ad0177f96054100acc353d4e470659084566e3536
2026-12-02 13:29:37 UTC  APPLY  places=12 changed=2 page_sha256=662474f75043670e134b8f34500be783a5696e79ad650db528f4acba608a5b42 answers_sha256=645a375f16cd47f5fbd37face0dbbb171590b7d0e20e64647737e05125209e81 unknown_commands=0
2026-12-02 13:29:37 UTC  DONE  all conditions hold
2026-12-02 13:32:36 UTC  DONE  all conditions hold
2026-12-02 13:35:49 UTC  DONE  all conditions hold
```
