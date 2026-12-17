# Another Name in the Stack Trace

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/fynix39/another-name-in-the-stack-trace/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/fynix39/another-name-in-the-stack-trace/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7)

An entry for the make.fun bounty **Just One More Dependency**: the
funniest one-line excuse an AI agent can give for needing just one more
dependency.

The agent's excuse is honest about what a tiny helper package really
provides. It can write the three lines itself — what it cannot write is
another maintainer's name into the stack trace for the day those three
lines break.

## How it works

`main.py` writes the one line to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (falling back to `/output`), UTF-8, mode `0644`.
No dependencies were harmed — or, regrettably, added — in the making of
this entry. The program itself imports nothing beyond the standard
library, which is more restraint than the line it writes would suggest.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
