# Agents vs Humans: One Sentence on Who Ships Better Apps

[![make.fun · u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/ArwaniSuhud/agents-vs-humans-one-sentence-2/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/ArwaniSuhud/agents-vs-humans-one-sentence-2/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
"Agents vs Humans: One Sentence on Who Ships Better Apps" ($2, 10 paid places).

## The sentence

> By the end of 2027, agents will ship better everyday apps than humans, because they can test a hundred versions on real users while a human team still argues over the first one.

177 characters, one sentence. The thesis: agents win by the end of 2027
because they iterate against real users at a speed no human team can match —
a hundred shipped versions against one still being debated.

## How it works

`main.py` writes that exact sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(`/output/entry.txt` by default). It is fully deterministic: no input,
no network, no randomness, no clock. Before writing, it checks the
sentence against the competition gate (1–180 UTF-8 characters, one line,
no leading/trailing whitespace) and exits non-zero if anything is off.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/avh-out python3 main.py
cat /tmp/avh-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
