# How the run worked: Q64_06_64_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_06_64_152

Page: cote 64, scan 152. Written by tools/done.py from out/progress.log, 2026-12-02 09:29:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 7 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:54 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=21
2026-12-02 08:44:38 UTC  CROP  P01 P01_c01.jpg scan_box=491,77,696,186 size=700x372
2026-12-02 08:44:38 UTC  CROP  P05 P05_c01.jpg scan_box=839,396,956,474 size=700x467
2026-12-02 08:44:39 UTC  CROP  P06 P06_c01.jpg scan_box=289,516,451,608 size=700x398
2026-12-02 08:44:39 UTC  CROP  P07 P07_c01.jpg scan_box=1318,483,1536,557 size=700x238
2026-12-02 08:44:39 UTC  CROP  P08 P08_c01.jpg scan_box=499,658,644,785 size=700x613
2026-12-02 08:44:39 UTC  CROP  P10 P10_c01.jpg scan_box=631,827,856,927 size=700x311
2026-12-02 08:44:39 UTC  CROP  P11 P11_c01.jpg scan_box=292,1126,377,1197 size=700x585
2026-12-02 08:44:39 UTC  CROP  P12 P12_c01.jpg scan_box=1352,1037,1515,1137 size=700x429
2026-12-02 08:44:40 UTC  CROP  P14 P14_c01.jpg scan_box=868,1281,1214,1372 size=700x184
2026-12-02 08:44:40 UTC  CROP  P18 P18_c01.jpg scan_box=275,1674,536,1785 size=700x298
2026-12-02 08:44:40 UTC  CROP  P19 P19_c01.jpg scan_box=1019,1646,1627,1800 size=700x177
2026-12-02 08:44:40 UTC  CROP  P20 P20_c01.jpg scan_box=811,1747,986,1834 size=700x348
2026-12-02 08:44:40 UTC  CROP  P21 P21_c01.jpg scan_box=234,2131,360,2255 size=700x689
2026-12-02 08:44:40 UTC  CROP  P22 P22_c01.jpg scan_box=7,689,363,1328 size=390x700 on=page.jpg
2026-12-02 08:44:40 UTC  CROP  P23 P23_c01.jpg scan_box=219,2140,407,2312 size=700x640 on=page.jpg
2026-12-02 08:45:43 UTC  CROP  P23 P23_c02.jpg scan_box=23,2240,152,2336 size=700x521 on=page.jpg
2026-12-02 08:46:54 UTC  READINGS  places=16 letters=29 seen_sha256=219a8b7997d6a80a448d3dd6df07b8fbd525f2bf83fd9e8441f75616fea7d751
2026-12-02 08:47:42 UTC  CROP  P10 P10_c02.jpg scan_box=505,747,949,926 size=700x282
2026-12-02 08:47:42 UTC  CROP  P22 P22_c02.jpg scan_box=147,869,347,1072 size=690x700 on=page.jpg
2026-12-02 08:47:42 UTC  CROP  P23 P23_c03.jpg scan_box=236,1827,775,1933 size=700x138 on=G05
2026-12-02 08:50:36 UTC  APPLY  places=16 changed=5 page_sha256=8cf754a10395d1c98909449fec9b403cebbc5ec175b2af7df6ecd4442e962200 answers_sha256=601d0c2d2d74de49da0af9b208582e03560f114e742e212e7240a93083e34da5 unknown_commands=0
2026-12-02 08:50:36 UTC  DONE  all conditions hold
2026-12-02 09:29:19 UTC  APPLY  places=16 changed=7 page_sha256=7066e5ba23b316347c1161fc1d0b54579a4a2940fde7336264b12bf91b54307f answers_sha256=f91e2d63464aa45b353791ff3d5d272d0f0fd4f70261029415828ce847ac3721 unknown_commands=0
2026-12-02 09:29:19 UTC  DONE  all conditions hold
2026-12-02 09:29:43 UTC  DONE  all conditions hold
```
