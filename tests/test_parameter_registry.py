"""Every model's definitions and the protocol's constants against docs/parameter_registry.json (definition audit,
07.12.2026). A value that changes without the registry fails here, so a definition cannot fall back silently (as the
too-early window did on 04.12.2026, run register R79). Update the registry together with the change, with its source."""
import dataclasses
import hashlib
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments/dirgnn", "experiments/phase3", "experiments", ""):
    sys.path.insert(0, str(ROOT / sub))

import mro.simulator as S  # noqa: E402
import failure_model as F  # noqa: E402

REGISTRY = json.loads((ROOT / "docs" / "parameter_registry.json").read_text())


def resolve(definition):
    channel, rlf, execution, ping_pong = definition
    out = {}
    for prefix, obj in (("channel", channel), ("rlf", rlf), ("execution", execution)):
        for f in dataclasses.fields(obj):
            out[f"{prefix}.{f.name}"] = repr(getattr(obj, f.name))
    out["ping_pong_steps"] = repr(ping_pong)
    return out


def defaults():
    return {f"{cls.__name__}.{f.name}": repr(f.default) for cls in (S.ChannelConfig, S.HandoverExecution)
            for f in dataclasses.fields(cls) if f.default is not dataclasses.MISSING}


def defaults_hash():
    """Hash of the defaults without the options added later whose default changes no run (registry options_added_off)."""
    d = {k: v for k, v in defaults().items() if k not in REGISTRY["options_added_off"]}
    return hashlib.sha256(json.dumps(d, sort_keys=True).encode()).hexdigest()[:16]


def test_options_added_later_keep_their_off_default():
    current = defaults()
    for key, entry in REGISTRY["options_added_off"].items():
        assert current.get(key) == entry["default"], f"{key}: default {current.get(key)}, registry {entry['default']}"
        assert entry["added"] and entry["why"]


OPTION_FIELDS = ("default", "added", "why", "decision", "commit", "identity_file")


def option_entry_problems(key, entry, root=ROOT):
    """What an options_added_off entry lacks: its fields, a commit id, and an identity-check
    file in the repository that names the option and its commit."""
    problems = [f"{key}: no {f}" for f in OPTION_FIELDS if not str(entry.get(f, "")).strip()]
    commit = str(entry.get("commit", ""))
    if commit and not (7 <= len(commit) <= 40 and all(c in "0123456789abcdef" for c in commit)):
        problems.append(f"{key}: commit {commit!r} is not a commit id")
    path = root / str(entry.get("identity_file", ""))
    if entry.get("identity_file") and not path.is_file():
        problems.append(f"{key}: identity file {entry['identity_file']} not found")
    elif entry.get("identity_file"):
        text = path.read_text()
        name = key.split(".")[-1]
        if name not in text or commit not in text:
            problems.append(f"{key}: identity file does not name {name} and commit {commit}")
    return problems


def test_options_added_off_carry_source_commit_and_identity_check():
    problems = [p for key, entry in REGISTRY["options_added_off"].items() for p in option_entry_problems(key, entry)]
    assert not problems, problems


def test_option_guard_fails_on_a_bad_entry(tmp_path):
    (tmp_path / "id.md").write_text("interference_rest_db 7e08c2f")
    good = {"default": "0.0", "added": "R92", "why": "w", "decision": "d", "commit": "7e08c2f", "identity_file": "id.md"}
    assert option_entry_problems("C.interference_rest_db", good, tmp_path) == []
    for field in OPTION_FIELDS:
        assert option_entry_problems("C.interference_rest_db", {**good, field: ""}, tmp_path), field
    assert option_entry_problems("C.interference_rest_db", {**good, "identity_file": "missing.md"}, tmp_path)
    assert option_entry_problems("C.interference_rest_db", {**good, "commit": "not-a-sha"}, tmp_path)
    (tmp_path / "id.md").write_text("another option")
    assert option_entry_problems("C.interference_rest_db", good, tmp_path)


def test_defaults_belong_to_the_simulator_version():
    hashes = REGISTRY["default_hashes"]
    assert S.SIM_VERSION == REGISTRY["sim_version"], "SIM_VERSION changed: record it in the registry"
    assert defaults_hash() == hashes[str(S.SIM_VERSION)], \
        "a default changed: bump mro.simulator.SIM_VERSION and add its hash to docs/parameter_registry.json"
    assert len(set(hashes.values())) == len(hashes), "two simulator versions with the same defaults"


def test_base_model_matches_the_registry_with_a_source_for_every_value():
    base = resolve(F.MODELS[REGISTRY["base_model"]])
    assert set(base) == set(REGISTRY["base"])
    for key, value in base.items():
        entry = REGISTRY["base"][key]
        assert value == entry["value"], f"{key}: {value} in the code, {entry['value']} in the registry"
        assert entry["source"] and entry["decision"]


def test_every_model_is_registered_with_its_differences_and_their_sources():
    base = resolve(F.MODELS[REGISTRY["base_model"]])
    current = {m for m in F.MODELS if m not in REGISTRY["historical_models"] and m != REGISTRY["base_model"]}
    assert current == set(REGISTRY["models"]), "a model was added or removed without the registry"
    assert set(REGISTRY["historical_models"]) == set(F.HISTORICAL_MODELS)
    for name in current:
        diff = {k: v for k, v in resolve(F.MODELS[name]).items() if base[k] != v}
        entry = REGISTRY["models"][name]
        assert diff == entry["diff"], f"{name}: definitions differ from the registry"
        assert entry["purpose"]
        for key in diff:
            assert REGISTRY["field_sources"].get(key), f"{name}: no source for {key}"


@pytest.mark.parametrize("key", list(REGISTRY["protocol"]))
def test_protocol_constants(key):
    import data
    import front
    import headroom
    import screen
    import stats
    modules = {"data": data, "common": data.C, "headroom": headroom, "screen": screen, "stats": stats, "front": front}
    module, name = key.split(".")
    value = getattr(modules[module], name)
    assert repr(value) == REGISTRY["protocol"][key]["value"], f"{key} = {value!r}"
    assert REGISTRY["protocol"][key]["source"]


OBSERVABILITY = REGISTRY["observability"]


@pytest.mark.parametrize("item", list(OBSERVABILITY["items"]))
def test_observability_choice_is_the_base_value_with_a_source_and_its_other_sides(item):
    entry = OBSERVABILITY["items"][item]
    base = REGISTRY["base"]
    for key, value in entry["keys"].items():
        assert base[key]["value"] == value, f"{item}: adopted {value}, base model {base[key]['value']}"
    assert entry["adopted"] and entry["source"] and entry["decision"] and entry["other_sides"]
    assert (ROOT / entry["quote"].split(" ")[0]).exists(), f"{item}: quote file missing"


def test_observability_arms_exist_in_the_sensitivity_tool():
    import definitions_sensitivity as D
    named = {a.split(" ")[0] for e in OBSERVABILITY["items"].values() for a in e["arms"]} - {"all"}
    assert named <= set(D.ARMS), named - set(D.ARMS)
    assert set(D.ARMS) - {"A_base"} <= named, "an arm of the tool is not tied to a definition"


def test_relabelled_windows_move_labels_but_not_failures():
    """The too-early window only relabels: every radio link failure keeps a type at every window."""
    import definitions_sensitivity as D
    out = D.one_run((D.arms("dirgnn_umi_meas")["A_base"], 100, 10050, 1))
    kinds = ("too_late", "too_early_rlf", "too_early_state3", "wrong_cell_rlf", "wrong_cell_state3", "coverage")
    totals = {w: sum(out[f"w{w}s_{k}"] for k in kinds) for w in D.WINDOWS_S}
    assert set(totals.values()) == {out["rlf_total"]}


def test_every_cited_specification_has_a_version_entry():
    """Each 3GPP document the registry cites names the version read and the clauses on file."""
    import re
    versions = REGISTRY["spec_versions"]
    cited = set(re.findall(r"\b(T[RS] \d{2}\.\d{3})", json.dumps({k: v for k, v in REGISTRY.items()
                                                                  if k != "spec_versions"})))
    assert cited <= set(versions), f"cited without a version entry: {sorted(cited - set(versions))}"
    for spec, entry in versions.items():
        if spec != "rule":
            assert entry["version"] and entry["record"] and entry["read"] and entry["not on file"], spec


def test_every_model_names_its_basis():
    """A model's purpose or basis names a run id, a decision or the log section it comes from."""
    import re
    for name, entry in REGISTRY["models"].items():
        text = entry["purpose"] + " " + entry.get("basis", "")
        assert re.search(r"\bR\d+|the author|Aravanis|audit|hypothesis_log|\d{2}\.\d{2}\.\d{4}", text), name
