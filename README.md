# flows

Humanfia's [hmz](https://github.com/humanfia/humanize) flows, one directory each. Every flow is
released on its own and listed in the [flowverse](https://github.com/humanfia/flowverse), which
pins each version to a commit of this repository and to the flow's directory in it.

| Flow | What it does | Docs |
| --- | --- | --- |
| `ralph_loop` | The task again and again, a fresh session every round, until the budget is spent. | [docs](ralph_loop/README.md) |
| `stateful_ralph` | The Ralph loop with memory: the task again and again in one session that remembers every round. | [docs](stateful_ralph/README.md) |
| `continue_loop` | The task once, then "continue" in the same session until the budget is spent. | [docs](continue_loop/README.md) |
| `goal` | The harness's own /goal: the task set once as the agent's goal, worked until it is met or the budget is spent. | [docs](goal/README.md) |
| `flame_chase` | Two agents take turns on the same task, each turn a fresh session, until the budget is spent. | [docs](flame_chase/README.md) |
| `flame_chasoid` | The flame chase and its variants (agent cleanup, fixed interrupt, parallel lanes) as subflows of one flow. | [docs](flame_chasoid/README.md) |
| `rlar` | An actor works in one session until a fresh reviewer, reading the repository each round, says the task is done. | [docs](rlar/README.md) |
| `humanize1` | PolyArch/humanize's gen-idea, gen-plan and RLCR loops: plan first, then build under review. | [docs](humanize1/README.md) |

## Install

In `hmz`, open `/flows`, go to **Flowverses** and install a flow from the official flowverse; or
run one straight from here at a release, `hmz exec -f git+https://github.com/humanfia/flows@ralph_loop-v0.1.0#ralph_loop ...`.

## Layout

```text
<flow>/            the flow, with its README: what its manifest's `subdir` names, and all hmz installs
<flow>/hmz.toml    what the flow is and the entries it is called by
tests/<flow>/      its tests; tests/doubles.py and tests/conftest.py are shared
```

A flow imports nothing from outside its own directory, since that directory is all hmz copies.

Each flow's `hmz.toml` describes it to hmz releases that read the format: its `id` (the
name it is called by), `name`, `description`, `url`, and one `[entries.<key>]` table per
flow it can be called as, `<id>:<key>`, with `function = "<module>:<attr>"` naming a
`@flow` relative to the flow's directory (`__init__` is its `__init__.py`). A flow with one
entry is called by its `id` alone. Earlier hmz releases ignore the file and import the
directory as before. `tests/test_manifests.py` checks every manifest.

## Releasing

Releases are tagged `<flow>-v<version>`, `ralph_loop-v0.2.0`, and listed by a manifest in the
flowverse with `repo: humanfia/flows`, `ref: <the tag>`, the commit it points at and
`subdir: <flow>`. A version changing nothing else merges there by itself once its checks pass.

The versions released before the flows moved here keep their original commits, which this
repository's history holds, and their original tags under the `<flow>-` prefix.

## Development

```sh
uv sync
uv run pytest --ignore=tests/flame_chasoid
uv run --no-default-groups --group dev --group hmz-flame-chasoid pytest tests/flame_chasoid
uv run ruff check && uv run ruff format --check
```

`flame_chasoid` is tested against the hmz the flowverse installs with; the other flows' tests
still read their declared interface as an earlier hmz reports it, so they run against that one.

## License

[Apache-2.0](LICENSE) © Humanfia
