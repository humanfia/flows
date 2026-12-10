# Flame-Chase

Flame-Chase, `flame_chase`, as an hmz flow: two agents take turns on the same task, each turn a fresh session, until the budget is spent.

Two agents take turns on the same task. Each turn is a fresh session, so the two share nothing
but the repository. It is the `flame_chase` that [FlowBench](https://humanfia.ai/flowbench/)
scores; its variants are in [flame_chasoid](../flame_chasoid/README.md).

## Table of Contents

- [Install](#install)
- [Usage](#usage)
  - [What ends it](#what-ends-it)
  - [Picking it up](#picking-it-up)
- [Maintainers](#maintainers)
- [Contributing](#contributing)
- [License](#license)

## Install

You need [hmz](https://github.com/humanfia/humanize). In hmz, open `/flow`, go to
**Flowverses → official → Flame-Chase** and **Install** it.

To run a release without installing it, name it by its git ref:

```sh
hmz exec -f git+https://github.com/humanfia/flows@flame_chase-v0.2.0#flame_chase ...
```

## Usage

```text
❯ $flame_chase the task
```

```sh
hmz exec -f flame_chase -a first_chaser=claude/claude-opus-5:high \
    -a second_chaser=codex/gpt-5.6-sol:high \
    -p budget.cost=10 "the task"
```

| Role | Needs | |
| --- | --- | --- |
| `first_chaser` | nothing | Takes the first turn, and every other one after. |
| `second_chaser` | nothing | Takes the turns between. |

Each chaser's turn may be given a quota of its own. A turn that reaches its quota is cut off at
once, and the other chaser takes over from what it left in the repository.

| Param | Default | |
| --- | --- | --- |
| `first_chaser_duration` | none | Seconds one turn of the first chaser may run for. |
| `first_chaser_cost` | none | USD one turn of the first chaser may spend. |
| `first_chaser_output_tokens` | none | Tokens one turn of the first chaser may write. |
| `second_chaser_duration` | none | Seconds one turn of the second chaser may run for. |
| `second_chaser_cost` | none | USD one turn of the second chaser may spend. |
| `second_chaser_output_tokens` | none | Tokens one turn of the second chaser may write. |

```sh
hmz exec -f flame_chase -a first_chaser=claude/claude-opus-5:high \
    -a second_chaser=codex/gpt-5.6-sol:high \
    -p budget.cost=10 -p first_chaser_cost=1.5 -p second_chaser_duration=600 "the task"
```

### What ends it

The run's budget: the turn that finds it spent ends the run. A turn that fails ends the run with
that failure, once hmz has retried what could be retried.

### Picking it up

Whose turn is next is kept, so `--resume` picks up with that chaser.

Another flow can call it by ref, `load("flame_chase")`; see
[A flow that calls a flow](https://humanfia.ai/humanize/weaver/calling-flows).

## Maintainers

[@futrime](https://github.com/futrime), as listed in [`.github/CODEOWNERS`](.github/CODEOWNERS).

## Contributing

Issues and pull requests are welcome. The flow is the `flame_chase/` directory; its tests are in
`tests/`. With [uv](https://docs.astral.sh/uv/):

```sh
uv sync
uv run ruff check
uv run ruff format --check
uv run pytest
```

CI runs the same on every pull request. A release is a `flame_chase-vX.Y.Z` tag on `main`: hmz
users see it once they fetch the official flowverse, whose flow-ref in
[humanfia/flowverse](https://github.com/humanfia/flowverse) takes this repository's tags
for versions.

## License

[Apache-2.0](../LICENSE) © Humanfia
