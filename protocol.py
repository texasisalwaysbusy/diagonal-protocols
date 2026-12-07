"""Exact branch enumeration for real diagonal single-qubit measurements."""
import argparse
import json
from fractions import Fraction
from pathlib import Path


def rational(value):
    if type(value) not in (int, str):
        raise ValueError("Use an integer or a fraction string.")
    return Fraction(value)


def evaluate(amplitudes, tree):
    """Return exact outcome probabilities, relative kets and mean depth."""
    if not isinstance(amplitudes, dict) or not amplitudes:
        raise ValueError("Supply a nonempty mapping of bit strings to amplitudes.")
    width = len(next(iter(amplitudes)))
    if not width or any(len(key) != width or set(key) - {"0", "1"} for key in amplitudes):
        raise ValueError("Basis labels must be nonempty binary strings of equal width.")
    initial = {key: rational(value) for key, value in amplitudes.items()}
    norm = sum(value**2 for value in initial.values())
    if not norm:
        raise ValueError("The input vector is zero.")
    leaves = []

    def visit(state, node, path):
        if node is None:
            mass = sum(value**2 for value in state.values())
            if mass:
                leaves.append(dict(path=path, probability=mass/norm, amplitudes=state))
            return
        actor = node["qubit"]
        if type(actor) is not int or not 0 <= actor < width:
            raise ValueError("Qubit index out of range.")
        outcomes = node["outcomes"]
        if not isinstance(outcomes, dict) or not outcomes:
            raise ValueError("Supply named outcomes.")
        totals = [Fraction(0), Fraction(0)]
        for label, outcome in outcomes.items():
            low, high = map(rational, outcome["diagonal"])
            totals[0] += low**2
            totals[1] += high**2
            branch = {key: value * (high if key[actor] == "1" else low)
                      for key, value in state.items()}
            visit(branch, outcome["next"], path + [label])
        if totals != [1, 1]:
            raise ValueError("Incomplete instrument at " + repr(path))

    visit(initial, tree, [])
    mean = sum(leaf["probability"] * len(leaf["path"]) for leaf in leaves)
    return dict(leaves=leaves, mean_measurements=mean)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    data = json.loads(parser.parse_args().input.read_text(encoding="utf-8"))
    print(json.dumps(evaluate(data["amplitudes"], data["tree"]), default=str, indent=2))
