#!/usr/bin/env python3
"""CEL regression harness for the NeuroAnswer endocrine model.

Loads the rules in cel/rules/, evaluates them against the datasets in
data/ per the manifest in cel/tests.json, and reports pass/fail per
assertion. Report-only entries (expect: null) print their measured
value without asserting.

Requires celpy (from the cel-python package):
    pip install cel-python

Exit code 0 = every assertion held. 1 = at least one failed.
"""
import json
import sys
from pathlib import Path

import celpy

ROOT = Path(__file__).resolve().parent.parent
CEL_DIR = ROOT / "cel"


def load_rule(env, name):
    text = (CEL_DIR / "rules" / f"{name}.cel").read_text()
    lines = [ln for ln in text.splitlines() if not ln.strip().startswith("//")]
    return env.program(env.compile("\n".join(lines)))


def main():
    manifest = json.loads((CEL_DIR / "tests.json").read_text())
    datasets = {
        key: json.loads((ROOT / rel).read_text())
        for key, rel in manifest["datasets"].items()
    }
    env = celpy.Environment()
    programs = {}
    failures = 0
    for test in manifest["tests"]:
        rule = test["rule"]
        if rule not in programs:
            programs[rule] = load_rule(env, rule)
        scope = test["scope"]
        if scope == "single":
            activation = {"state": datasets[test["state"]]}
            label = f"{rule} [{test['state']}]"
        elif scope == "paired":
            activation = {
                "state": datasets[test["state"]],
                "reference": datasets[test["reference"]],
            }
            label = f"{rule} [{test['state']} vs {test['reference']}]"
        elif scope == "trajectory":
            activation = {
                "standing": datasets["patient-zero"],
                "earlier": datasets["er1"],
                "later": datasets["er2"],
            }
            label = f"{rule} [pz/er1/er2]"
        elif scope == "kinetics":
            activation = {"ctx": test["ctx"]}
            label = f"{rule} [ctx={test['ctx']}]"
        else:
            print(f"SKIP  {rule}: unknown scope {scope}")
            continue
        result = programs[rule].evaluate(celpy.json_to_cel(activation))
        expect = test.get("expect")
        if expect is None:
            print(f"MEAS  {label} = {result} (report only)")
        elif result == expect:
            print(f"PASS  {label} = {result}")
        else:
            failures += 1
            print(f"FAIL  {label} = {result} (expected {expect})")
    print(f"\n{'ALL ASSERTIONS HELD' if failures == 0 else f'{failures} FAILURE(S)'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
