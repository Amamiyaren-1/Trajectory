"""Offline scoring of the two released benchmark projections. Python 3.10+."""
import json
from pathlib import Path


def votes(judge, model):
    return {(case, criterion): score for case, ratings in judge[model].items()
            for criterion, score in enumerate(ratings)}


def main():
    data = json.loads(Path(__file__).with_name("scoring-data.json").read_text(encoding="utf-8"))
    for split, cases in data["stage1_choice"].items():
        for version in cases[0]["orders"]:
            total = sum(all(order[i] == row["key"][i] for order in row["orders"][version])
                        for row in cases for i in range(2))
            print(f"Stage 1 {split} {version}: {total}/{len(cases)*2}")
    for version in ["v0", "v2"]:
        a, b = [votes(j, version) for j in data["stage1_open"]]
        stable = sum(bool(value and b[key]) for key, value in a.items())
        print(f"Stage 1 open {version}, both orders: {stable}/{len(a)}")
    cases = data["stage2_choice"]
    for version in ["baseline", "candidate"]:
        correct = sum(choice == expected for case in cases for pair in case["observed"][version].values()
                      for choice, expected in zip(pair, case["key"], strict=True))
        print(f"Stage 2 closed {version}: {correct}/{len(cases)*4}")
    judges = data["stage2_open"]
    for i, judge in enumerate(judges, 1):
        for version in ["baseline", "stage2"]:
            values = votes(judge, version)
            print(f"Stage 2 open judge {i} {version}: {sum(values.values())}/{len(values)}")
    aligned = [(a, votes(judges[1], version)[key]) for version in ["baseline", "stage2"]
               for key, a in votes(judges[0], version).items()]
    print(f"Stage 2 open agreement: {sum(a == b for a, b in aligned)}/{len(aligned)}")


if __name__ == "__main__":
    main()
