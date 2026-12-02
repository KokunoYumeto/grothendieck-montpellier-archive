# How the run worked: Q83_06_83_184

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_06_83_184

Page: cote 83, scan 184. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:11:09 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=13
2026-12-02 12:12:34 UTC  CROP  P01 P01_c01.jpg scan_box=344,153,448,220 size=700x451
2026-12-02 12:12:34 UTC  CROP  P02 P02_c01.jpg scan_box=873,263,1119,350 size=700x248
2026-12-02 12:12:35 UTC  CROP  P03 P03_c01.jpg scan_box=275,418,438,482 size=700x275
2026-12-02 12:12:35 UTC  CROP  P04 P04_c01.jpg scan_box=927,519,1025,584 size=700x464
2026-12-02 12:12:35 UTC  CROP  P04 P04_c02.jpg scan_box=425,574,661,650 size=700x225
2026-12-02 12:12:35 UTC  CROP  P08 P08_c01.jpg scan_box=645,839,988,914 size=700x153
2026-12-02 12:12:35 UTC  CROP  P13 P13_c01.jpg scan_box=434,2143,916,2238 size=700x138
2026-12-02 12:12:36 UTC  CROP  P13 P13_c02.jpg scan_box=1237,2199,1635,2335 size=700x239
2026-12-02 12:12:36 UTC  CROP  P14 P14_c01.jpg scan_box=1221,15,1664,203 size=700x297
2026-12-02 12:12:36 UTC  CROP  X01 X01_c01.jpg scan_box=533,1124,917,1204 size=700x146 on=G04
2026-12-02 12:13:31 UTC  CROP  P13 P13_c03.jpg scan_box=386,2234,971,2343 size=700x130
2026-12-02 12:13:32 UTC  CROP  P13 P13_c04.jpg scan_box=850,1564,1169,1665 size=700x222
2026-12-02 12:14:17 UTC  READINGS  places=7 letters=13 seen_sha256=3075e9e642ef3085a4b46e37b5ea26e2be5c225c5a107fcce8c45423a058049c
2026-12-02 12:17:02 UTC  APPLY  places=7 changed=5 page_sha256=daa711644d3b1dca317a40d1a5b6894ce1d216f949874d17706d8261a2b29b99 answers_sha256=393a01d347c8fa9712206ee5819e79fb6a45b2784bd6799779680c2037e6a3a2 unknown_commands=0
2026-12-02 12:17:02 UTC  DONE  all conditions hold
2026-12-02 12:55:25 UTC  DONE  all conditions hold
```
