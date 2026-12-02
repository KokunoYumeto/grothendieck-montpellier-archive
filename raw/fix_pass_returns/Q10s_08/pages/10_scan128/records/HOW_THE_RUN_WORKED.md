# How the run worked: Q10s_08_10_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_08_10_128

Page: cote 10, scan 128. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:01:54 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=36
2026-12-02 16:03:12 UTC  CROP  P08 P08_c01.jpg scan_box=658,288,855,363 size=700x266
2026-12-02 16:03:12 UTC  CROP  P09 P09_c01.jpg scan_box=927,292,1036,371 size=700x507
2026-12-02 16:03:13 UTC  CROP  P11 P11_c01.jpg scan_box=602,371,1014,445 size=700x126
2026-12-02 16:03:13 UTC  CROP  P20 P20_c01.jpg scan_box=1497,864,1667,931 size=700x276
2026-12-02 16:03:13 UTC  CROP  P22 P22_c01.jpg scan_box=792,1147,909,1217 size=700x419
2026-12-02 16:03:13 UTC  CROP  P30 P30_c01.jpg scan_box=257,1642,412,1697 size=700x248
2026-12-02 16:03:13 UTC  CROP  P31 P31_c01.jpg scan_box=548,1780,771,1844 size=700x201
2026-12-02 16:03:13 UTC  CROP  P33 P33_c01.jpg scan_box=1241,1845,1285,1915 size=440x700
2026-12-02 16:03:13 UTC  CROP  P34 P34_c01.jpg scan_box=1368,1891,1543,1981 size=700x360
2026-12-02 16:03:14 UTC  CROP  P36 P36_c01.jpg scan_box=812,1958,1263,2022 size=700x99
2026-12-02 16:03:14 UTC  CROP  P37 P37_c01.jpg scan_box=58,574,258,798 size=625x700 on=G02
2026-12-02 16:03:14 UTC  CROP  P41 P41_c01.jpg scan_box=38,1961,274,2124 size=700x483 on=G06
2026-12-02 16:05:05 UTC  CROP  P37 P37_c02.jpg scan_box=133,672,256,741 size=700x393 on=G02
2026-12-02 16:23:58 UTC  READINGS  places=12 letters=13 seen_sha256=1ec786a2e614f65fac7c14e80f0fadc1141d44bafa03251631dc57caf0c31178
2026-12-02 16:28:13 UTC  CROP  X01 X01_c01.jpg scan_box=751,448,823,505 size=700x554 on=G01
2026-12-02 16:30:32 UTC  APPLY  places=12 changed=9 page_sha256=91b39487f48dd40822f688d1de16d19fecc17f5fc9b91077a16cc50d8ddf8532 answers_sha256=a734699b164ce0079db03d67c65464a5de6966016a57c4797e5f30a06ecd6b1f unknown_commands=0
2026-12-02 16:30:32 UTC  DONE  all conditions hold
2026-12-02 16:31:44 UTC  DONE  all conditions hold
```
