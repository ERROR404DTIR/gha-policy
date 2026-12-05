# gha-policy

![Banner](assets/banner.svg)

Read-only checks for GitHub Actions workflow risks: mutable action tags, privileged pull-request triggers, broad token permissions and workflow_run review points.

## Run
Python 3.9+, standard library only.

```bash
python3 main.py .github/workflows
python3 main.py .github/workflows/deploy.yml
```

Exit code is 1 when findings exist. This is a lightweight heuristic checker, not a YAML parser or substitute for security review.

## Tests
```bash
python3 -m unittest discover -s tests -v
```

## License
MIT.