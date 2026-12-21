# ai-agent-starter

Constrain a planner to a fixed budget of read-only lookups.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Call `run(iter(["tea","finish"]), {"tea": 4}, 2)` for a completed trace. With a one-step budget the same plan stops before finish. The baseline uses a scripted planner with no model or network charges.

## Limitations

Each step consumes a key or the reserved finish action. Restrict the catalog to data the caller can see. Real model calls require independent time and spending limits.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
