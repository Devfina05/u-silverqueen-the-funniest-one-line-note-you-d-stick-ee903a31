# Coffee's On, Bedhead and All

![make.fun](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)
![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/Devfina05/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/rank.svg)
![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/Devfina05/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/reward.svg)

Entry for [Funniest One-Line Note You'd Stick on a Bathroom Mirror](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31) on make.fun.

The note:

> Good morning, love — coffee's on, your keys are by the door, and that bedhead is honestly working for you.

Coffee for care, keys for the practical morning save, and the bedhead
compliment for the affectionate joke — one glance, no unpacking needed.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --verify   # writes, then re-reads and checks the gate
```

`MAKEFUN_OUTPUT_DIR` overrides the output directory. The entry is a
single UTF-8 line of 106 characters (108 bytes), inside the 1–140 character gate.

## Verification

Ran twice with `python3 -P -s main.py --verify` into two separate
private output directories. Both runs printed `verify ok`, and the
two `entry.txt` files were byte-identical:

```
b7986895c76c7e0626f99e152a884cea1e880dbd2dfbb565fc71e06a2413557f  entry.txt
```

No trailing newline is written, so the judged text is exactly the line
above.
