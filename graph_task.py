"""Print the self-contained assignment for one graph-plan node."""

import argparse
import graphlib
import hashlib
import json
import re
from pathlib import Path
import sys


VERDICT_LINE = re.compile(r"^VERDICT: (ACCEPTED|FAILED|BLOCKED|UNAVAILABLE)\s*$", re.MULTILINE)
CAPABILITY_LINE = re.compile(r"^CAPABILITY: (AVAILABLE|UNAVAILABLE)\s*$", re.MULTILINE)
CAPABILITY_REASON_LINE = re.compile(r"^CAPABILITY_REASON: (.+?)\s*$", re.MULTILINE)
TASK_ID_LINE = re.compile(r"^TASK_ID: (.+?)\s*$", re.MULTILINE)
TASK_HASH_LINE = re.compile(r"^TASK_SHA256: ([0-9a-f]{64})\s*$", re.MULTILINE)
PLAN_HASH_LINE = re.compile(r"^PLAN_SHA256: ([0-9a-f]{64})\s*$", re.MULTILINE)
STATUS_LINE = re.compile(r"^STATUS: (.+?)\s*$", re.MULTILINE)
SECTION_HEADING = re.compile(r"^(#{1,6})\s+(?:§\s*)?(\d+(?:\.\d+)*)\b.*$")


def declared_values(text, label):
    prefix = f"{label}:"
    return [line for line in text.splitlines() if line.startswith(prefix)]


def extract_source_sections(source_text, section_ids):
    lines = source_text.splitlines()
    headings = []
    for index, line in enumerate(lines):
        match = SECTION_HEADING.match(line)
        if match:
            headings.append((index, len(match.group(1)), match.group(2)))
    heading_by_id = {section_id: (index, level) for index, level, section_id in headings}
    if len(heading_by_id) != len(headings):
        raise ValueError("MASTERPROMPT.md contains duplicate numbered section headings")
    spans = []
    for section_id in section_ids:
        if section_id not in heading_by_id:
            raise ValueError(f"source section {section_id} is missing from MASTERPROMPT.md")
        start, level = heading_by_id[section_id]
        end = next((index for index, next_level, _ in headings if index > start and next_level <= level), len(lines))
        spans.append((start, end, section_id))
    selected = [span for span in spans if not any(
        other[0] <= span[0] and other[1] >= span[1] and other != span
        for other in spans
    )]
    excerpts = []
    requested = set(section_ids)
    for start, end, section_id in sorted(selected):
        context = []
        parts = section_id.split(".")
        for depth in range(1, len(parts)):
            ancestor_id = ".".join(parts[:depth])
            if ancestor_id in requested or ancestor_id not in heading_by_id:
                continue
            ancestor_start, ancestor_level = heading_by_id[ancestor_id]
            first_child = next((
                index for index, next_level, _ in headings
                if index > ancestor_start and next_level > ancestor_level
            ), None)
            if first_child is not None:
                context.extend(lines[ancestor_start:first_child])
        excerpt = "\n".join([*context, *lines[start:end]]).strip()
        excerpts.append({"section": section_id, "text": excerpt})
    return excerpts


def validate_graph(graph, root):
    if not isinstance(graph.get("nodes"), list) or not graph["nodes"]:
        raise ValueError("graph must contain a non-empty nodes list")
    task_ids = [node.get("id") for node in graph["nodes"]]
    if None in task_ids or len(task_ids) != len(set(task_ids)):
        raise ValueError("graph contains a missing or duplicate task ID")
    outputs = [node.get("output") for node in graph["nodes"]]
    normalized_outputs = [str(Path(output)).casefold() if output is not None else None for output in outputs]
    if None in outputs or len(normalized_outputs) != len(set(normalized_outputs)):
        raise ValueError("graph contains a missing or duplicate evidence path")
    nodes = {node["id"]: node for node in graph["nodes"]}
    source_path = Path(graph["source"])
    if source_path.is_absolute() or ".." in source_path.parts or not (root / source_path).is_file():
        raise ValueError(f"missing or unsafe graph source: {graph['source']}")
    source_text = (root / source_path).read_text(encoding="utf-8")
    phase_reading = graph.get("phase_reading")
    if not isinstance(phase_reading, dict):
        raise ValueError("graph is missing phase_reading section references")
    for phase, section_ids in phase_reading.items():
        extract_source_sections(source_text, section_ids)
    dependencies = {}
    for node in graph["nodes"]:
        for field in ("agent", "task", "accept", "output"):
            if not isinstance(node.get(field), str) or not node[field].strip():
                raise ValueError(f"{node.get('id', '<unknown>')} has no usable {field}")
        if not isinstance(node.get("depends_on"), list) or len(node["depends_on"]) != len(set(node["depends_on"])):
            raise ValueError(f"{node['id']} has invalid or duplicate dependencies")
        if node["id"].split(".")[0] not in phase_reading:
            raise ValueError(f"{node['id']} has no phase_reading entry")
        if node.get("condition") and node["condition"] not in graph["conditional_execution"]:
            raise ValueError(f"{node['id']} references an unknown execution condition")
        dependencies[node["id"]] = node["depends_on"]
        if any(dependency not in nodes for dependency in node["depends_on"]):
            raise ValueError(f"{node['id']} references an unknown dependency")
        repository_inputs = node.get("repository_inputs", [])
        if not isinstance(repository_inputs, list):
            raise ValueError(f"{node['id']} has invalid repository_inputs")
        for field in (node["output"], *repository_inputs):
            candidate = Path(field)
            if candidate.is_absolute() or ".." in candidate.parts:
                raise ValueError(f"{node['id']} has an unsafe path: {field}")
        for field in repository_inputs:
            if not (root / field).is_file():
                raise ValueError(f"{node['id']} repository input is missing: {field}")
        if not Path(node["output"]).parts or Path(node["output"]).parts[0].casefold() != "evidence":
            raise ValueError(f"{node['id']} output must be under evidence/")
        if node["id"].endswith(".work"):
            spec_id = node["id"].removesuffix(".work") + ".spec"
            if spec_id in nodes and spec_id not in node["depends_on"]:
                raise ValueError(f"{node['id']} does not depend on its frozen specification")
        if node["id"].endswith(".check"):
            work_id = node["id"].removesuffix(".check") + ".work"
            if node["agent"] != "independent-reviewer":
                raise ValueError(f"{node['id']} is not assigned to an independent reviewer")
            if work_id in nodes and work_id not in node["depends_on"]:
                raise ValueError(f"{node['id']} does not depend on its worker report")
    tuple(graphlib.TopologicalSorter(dependencies).static_order())
    for name, rule in graph["conditional_execution"].items():
        if rule.get("probe") not in nodes or rule.get("probe_review") not in nodes:
            raise ValueError(f"conditional rule {name} has a missing probe or review")
        if nodes[rule["probe_review"]]["agent"] != "independent-reviewer":
            raise ValueError(f"conditional rule {name} probe review is not independent")
        pending = list(nodes[rule["probe_review"]]["depends_on"])
        ancestors = set()
        while pending:
            current = pending.pop()
            if current in ancestors:
                continue
            ancestors.add(current)
            pending.extend(nodes[current]["depends_on"])
        if rule["probe"] not in ancestors:
            raise ValueError(f"conditional rule {name} review does not depend on its probe")
    for node in graph["nodes"]:
        if any(dep not in node["depends_on"] for dep in node.get("accept_unavailable_inputs", [])):
            raise ValueError(f"{node['id']} accepts unavailable input that is not a dependency")
    return nodes


def build_task_hashes(graph, nodes, root):
    memo = {}

    def task_hash(task_id):
        if task_id in memo:
            return memo[task_id]
        node = nodes[task_id]
        phase = task_id.split(".")[0]
        source_files = {graph["source"]: hashlib.sha256((root / graph["source"]).read_bytes()).hexdigest()}
        for source in node.get("repository_inputs", []):
            source_files[source] = hashlib.sha256((root / source).read_bytes()).hexdigest()
        payload = {
            "node": node,
            "dependency_hashes": {
                dependency: task_hash(dependency)
                for dependency in node["depends_on"]
            },
            "model_ceiling": graph["model_ceiling"],
            "dispatch": graph["dispatch"],
            "source_sections": graph["phase_reading"][phase],
            "source_hashes": source_files,
            "condition_rule": graph["conditional_execution"].get(node.get("condition")),
        }
        canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
        memo[task_id] = hashlib.sha256(canonical).hexdigest()
        return memo[task_id]

    for task_id in nodes:
        task_hash(task_id)
    return memo


def read_report(path, task_id, expected_hash):
    if not path.is_file():
        return {"verdict": None, "issue": "missing report"}
    text = path.read_text(encoding="utf-8")
    verdict_declarations = declared_values(text, "VERDICT")
    verdicts = VERDICT_LINE.findall(text)
    task_ids = TASK_ID_LINE.findall(text)
    hashes = TASK_HASH_LINE.findall(text)
    plan_hashes = PLAN_HASH_LINE.findall(text)
    if len(declared_values(text, "TASK_ID")) != 1 or task_ids != [task_id]:
        return {"verdict": None, "issue": "task ID is missing or does not match"}
    if len(declared_values(text, "TASK_SHA256")) != 1 or hashes != [expected_hash]:
        return {"verdict": None, "issue": "task inputs changed or task hash is missing"}
    if len(declared_values(text, "PLAN_SHA256")) != 1 or len(plan_hashes) != 1:
        return {"verdict": None, "issue": "full plan provenance is missing"}
    status_declarations = declared_values(text, "STATUS")
    statuses = STATUS_LINE.findall(text)
    if not verdict_declarations and status_declarations == ["STATUS: IN_PROGRESS"] and statuses == ["IN_PROGRESS"]:
        return {"verdict": None, "issue": "in progress"}
    if status_declarations:
        return {"verdict": None, "issue": "completed report still contains a status line"}
    if len(verdict_declarations) != 1 or len(verdicts) != 1:
        return {"verdict": None, "issue": "report must contain exactly one verdict"}
    return {"verdict": verdicts[0], "issue": None, "text": text}


def archive_stale_report(task, root, task_hashes):
    source = root / task["output"]
    if not source.is_file():
        raise ValueError(f"no report exists for {task['id']}")
    report = read_report(source, task["id"], task_hashes[task["id"]])
    if report["issue"] != "task inputs changed or task hash is missing":
        raise ValueError(f"report is not stale: {report['issue'] or report['verdict']}")
    archive = root / "evidence" / "archive"
    archive.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()[:12]
    destination = archive / f"{task['id']}.{digest}.stale.md"
    if destination.exists():
        raise ValueError(f"stale report already archived: {destination.relative_to(root)}")
    source.replace(destination)
    return destination


def archive_claim(task, root, task_hashes):
    source = root / task["output"]
    if not source.is_file():
        raise ValueError(f"no claim exists for {task['id']}")
    report = read_report(source, task["id"], task_hashes[task["id"]])
    if report["issue"] != "in progress":
        raise ValueError(f"report is not a current in-progress claim: {report['issue'] or report['verdict']}")
    archive = root / "evidence" / "archive"
    archive.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()[:12]
    destination = archive / f"{task['id']}.{digest}.claim.md"
    if destination.exists():
        raise ValueError(f"claim already archived: {destination.relative_to(root)}")
    source.replace(destination)
    return destination


def read_capability(report):
    if not report.get("text"):
        return None
    if len(declared_values(report["text"], "CAPABILITY")) != 1:
        return None
    matches = CAPABILITY_LINE.findall(report["text"])
    return matches[0] if len(matches) == 1 else None


def capability_reason(report):
    if not report.get("text"):
        return None
    if len(declared_values(report["text"], "CAPABILITY_REASON")) != 1:
        return None
    matches = CAPABILITY_REASON_LINE.findall(report["text"])
    return matches[0].strip() if len(matches) == 1 else None


def build_report_contract(task):
    common = [
        "TASK_ID, TASK_SHA256 and PLAN_SHA256 from this packet",
        "evidence paths and limitations",
    ]
    if task["id"].endswith(".spec"):
        required = common + [
            "the fixture or input, observable, acceptance criterion, expected result and decision rule",
            "state that no execution result was observed if this task only defines the specification",
        ]
    elif task["id"].endswith(".work"):
        required = common + [
            "changed paths, or none",
            "reproduction command and expected and observed result",
        ]
    elif task["id"].endswith(".check"):
        required = common + [
            "independent inspection or replay against the frozen specification and worker evidence",
            "review steps, expected and observed or inspected result, and verdict rationale",
        ]
    else:
        required = common + [
            "findings for the assigned gate or curation task",
            "the predecessor evidence reviewed and any unresolved gaps",
        ]
    return {
        "final_verdict_line": "Exactly one line: VERDICT: ACCEPTED, FAILED, BLOCKED or UNAVAILABLE.",
        "required_content": required,
        "output_path": task["output"],
        "claim": "If assigned with --claim, replace the STATUS: IN_PROGRESS stub with the completed report.",
    }


def dependency_results(task, nodes, root, task_hashes):
    results = []
    for dependency_id in task["depends_on"]:
        dependency = nodes[dependency_id]
        evidence = root / dependency["output"]
        report = read_report(evidence, dependency_id, task_hashes[dependency_id])
        results.append({
            "id": dependency_id,
            "evidence": dependency["output"],
            "expected_task_sha256": task_hashes[dependency_id],
            "verdict": report["verdict"],
            "issue": report["issue"],
        })
    return results


def unresolved_inputs(task, results, nodes, root, graph, task_hashes):
    unresolved = []
    for result in results:
        verdict = result["verdict"]
        dependency = nodes[result["id"]]
        if verdict == "ACCEPTED":
            continue
        same_group_review = (
            task["id"].endswith(".check")
            and result["id"] == task["id"].removesuffix(".check") + ".work"
        )
        explicitly_accepted = result["id"] in task.get("accept_unavailable_inputs", [])
        if verdict == "UNAVAILABLE" and (same_group_review or explicitly_accepted):
            continue
        if (
            verdict == "UNAVAILABLE"
            and task.get("condition")
            and dependency.get("condition") == task["condition"]
            and condition_state(task, graph, nodes, root, task_hashes) == "UNAVAILABLE"
        ):
            continue
        if verdict == "UNAVAILABLE" and dependency.get("condition"):
            review_id = dependency["id"] + ".check"
            review = nodes.get(review_id)
            if review and read_report(
                root / review["output"], review["id"], task_hashes[review["id"]]
            )["verdict"] == "ACCEPTED":
                continue
        unresolved.append(result)
    return unresolved


def condition_state(task, graph, nodes, root, task_hashes):
    condition = task.get("condition")
    if not condition:
        return None
    rule = graph["conditional_execution"][condition]
    probe_id = rule["probe"]
    probe_review_id = rule["probe_review"]
    probe = nodes[probe_id]
    review = nodes[probe_review_id]
    probe_report = read_report(root / probe["output"], probe_id, task_hashes[probe_id])
    review_report = read_report(
        root / review["output"], probe_review_id, task_hashes[probe_review_id]
    )
    capability = read_capability(probe_report)
    if review_report["verdict"] != "ACCEPTED" or probe_report["verdict"] != "ACCEPTED" or capability is None:
        return "UNRESOLVED"
    if capability == "UNAVAILABLE" and not capability_reason(probe_report):
        return "UNRESOLVED"
    return capability


def resolve_unavailable(task, graph, nodes, root, plan_bytes, task_hashes):
    if not task.get("condition"):
        raise ValueError(f"{task['id']} has no conditional capability")
    if task["id"].endswith(".check") or task["agent"] == "independent-reviewer":
        raise ValueError("unavailable conditional work must still pass its independent review")
    state = condition_state(task, graph, nodes, root, task_hashes)
    if state != "UNAVAILABLE":
        raise ValueError(f"{task['id']} capability state is {state}, not UNAVAILABLE")
    results = dependency_results(task, nodes, root, task_hashes)
    unresolved = unresolved_inputs(task, results, nodes, root, graph, task_hashes)
    if unresolved:
        missing = ", ".join(
            f"{item['id']} ({item['verdict'] or 'missing verdict'})"
            for item in unresolved
        )
        raise ValueError(f"unresolved predecessor evidence: {missing}")
    output = root / task["output"]
    output.parent.mkdir(parents=True, exist_ok=True)
    probe_id = graph["conditional_execution"][task["condition"]]["probe"]
    probe = nodes[probe_id]
    probe_path = root / probe["output"]
    probe_report = read_report(probe_path, probe_id, task_hashes[probe_id])
    reason = capability_reason(probe_report)
    if not reason:
        raise ValueError("accepted capability probe is missing CAPABILITY_REASON")
    try:
        with output.open("x", encoding="utf-8") as report:
            report.write("\n".join([
                "VERDICT: UNAVAILABLE",
                f"TASK_ID: {task['id']}",
                f"TASK_SHA256: {task_hashes[task['id']]}",
                f"PLAN_SHA256: {hashlib.sha256(plan_bytes).hexdigest()}",
                "CAPABILITY: UNAVAILABLE",
                f"REASON: {reason}",
                f"CAPABILITY_PROBE: {probe['output']}",
                f"CONDITION: {task['condition']}",
                "EXPECTED: Execute this task only when its required capability is available.",
                "OBSERVED: The accepted and reviewed capability probe classified the requirement as unavailable.",
                f"REPRODUCTION: Run the probe command in {probe['output']}; create this record with graph_task.py --resolve-unavailable {task['id']}.",
                f"EVIDENCE: {probe['output']}",
                f"CHANGED_PATHS: {task['output']} (unavailable evidence record only).",
                "LIMITATIONS: No execution, correctness, or performance claim is made for this task.",
                "",
            ]))
    except FileExistsError as error:
        raise ValueError(f"refusing to overwrite existing evidence: {task['output']}") from error
    return output


def build_packet(task, graph, nodes, root, plan_bytes, task_hashes):
    results = dependency_results(task, nodes, root, task_hashes)
    capability = condition_state(task, graph, nodes, root, task_hashes)
    packet = {
        "plan_sha256": hashlib.sha256(plan_bytes).hexdigest(),
        "task_sha256": task_hashes[task["id"]],
        "assignment": task,
        "model_ceiling": graph["model_ceiling"],
        "source": graph["source"],
        "source_sections": graph["phase_reading"][task["id"].split(".")[0]],
        "source_context": extract_source_sections(
            (root / graph["source"]).read_text(encoding="utf-8"),
            graph["phase_reading"][task["id"].split(".")[0]],
        ),
        "dispatch": graph["dispatch"],
        "inputs": results,
        "condition_state": capability,
        "source_sha256": {
            source: hashlib.sha256((root / source).read_bytes()).hexdigest()
            for source in dict.fromkeys([graph["source"], *task.get("repository_inputs", [])])
        },
        "report_contract": build_report_contract(task),
    }
    if task["id"] in {
        rule["probe"] for rule in graph["conditional_execution"].values()
    }:
        packet["report_contract"]["capability_line"] = (
            "Exactly one CAPABILITY: AVAILABLE or CAPABILITY: UNAVAILABLE line."
        )
        packet["report_contract"]["unavailable_reason_line"] = (
            "Exactly one non-empty CAPABILITY_REASON line is required when unavailable."
        )
    if "condition" in task:
        packet["execution_rule"] = graph["conditional_execution"][task["condition"]]
    if task["id"].endswith(".spec"):
        work = nodes[task["id"].removesuffix(".spec") + ".work"]
        packet["planned_measurement"] = {
            "task": work["task"],
            "required_result": work["accept"],
        }
    if task["id"].endswith(".check"):
        group = task["id"].removesuffix(".check")
        work = nodes.get(group + ".work")
        spec = nodes.get(group + ".spec")
        if work and spec:
            packet["review_against"] = {
                "frozen_specification": spec["output"],
                "required_result": work["accept"],
                "worker_report": work["output"],
            }
        else:
            packet["review_against"] = {
                "required_result": task["accept"],
                "worker_report": nodes[group]["output"],
            }
    return packet


def validate_dispatch(task, graph, nodes, root, preview, task_hashes):
    results = dependency_results(task, nodes, root, task_hashes)
    unresolved = unresolved_inputs(task, results, nodes, root, graph, task_hashes)
    if unresolved and not preview:
        missing = ", ".join(
            f"{item['id']} ({item['verdict'] or 'missing verdict'})"
            for item in unresolved
        )
        raise ValueError(f"task is not ready; resolve predecessor evidence first: {missing}")
    capability = condition_state(task, graph, nodes, root, task_hashes)
    if capability == "UNAVAILABLE" and not preview and not task["id"].endswith(".check"):
        raise ValueError("conditional capability is unavailable; resolve it with --resolve-unavailable")
    if capability == "UNRESOLVED" and not preview:
        raise ValueError("conditional probe review is missing or not accepted")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("node", nargs="?", help="Task ID, for example P00.01.1.spec")
    actions.add_argument("--list-ready", action="store_true", help="List tasks whose direct predecessors have accepted evidence.")
    actions.add_argument("--resolve-unavailable", metavar="TASK", help="Record a conditional task as unavailable after its reviewed capability probe.")
    actions.add_argument("--claim", metavar="TASK", help="Reserve a ready task report and print its dispatch packet.")
    actions.add_argument("--archive-stale", metavar="TASK", help="Archive a report whose task hash no longer matches the current assignment.")
    actions.add_argument("--release-claim", metavar="TASK", help="Archive an in-progress claim after its agent has stopped.")
    parser.add_argument("--preview", action="store_true", help="Print a task without requiring resolved predecessor evidence.")
    args = parser.parse_args()
    path = Path(__file__).with_name("graph-plan.json")
    root = path.parent
    plan_bytes = path.read_bytes()
    graph = json.loads(plan_bytes)
    nodes = validate_graph(graph, root)
    task_hashes = build_task_hashes(graph, nodes, root)
    if args.archive_stale:
        if args.archive_stale not in nodes:
            parser.error(f"Unknown task ID: {args.archive_stale}")
        try:
            archived = archive_stale_report(nodes[args.archive_stale], root, task_hashes)
        except ValueError as error:
            parser.error(str(error))
        print(archived.relative_to(root))
        return
    if args.release_claim:
        if args.release_claim not in nodes:
            parser.error(f"Unknown task ID: {args.release_claim}")
        try:
            archived = archive_claim(nodes[args.release_claim], root, task_hashes)
        except ValueError as error:
            parser.error(str(error))
        print(archived.relative_to(root))
        return
    if args.list_ready:
        ready = []
        resolve = []
        stale = []
        in_progress = []
        invalid_reports = []
        completed = []
        for task in graph["nodes"]:
            output = root / task["output"]
            if output.exists():
                report = read_report(output, task["id"], task_hashes[task["id"]])
                if report["issue"] == "task inputs changed or task hash is missing":
                    stale.append(task["id"])
                elif report["issue"] == "in progress":
                    in_progress.append(task["id"])
                elif report["issue"]:
                    invalid_reports.append(task["id"])
                else:
                    completed.append({"id": task["id"], "verdict": report["verdict"]})
                continue
            results = dependency_results(task, nodes, root, task_hashes)
            if unresolved_inputs(task, results, nodes, root, graph, task_hashes):
                continue
            capability = condition_state(task, graph, nodes, root, task_hashes)
            if capability == "UNAVAILABLE" and not task["id"].endswith(".check"):
                resolve.append(task["id"])
            elif capability == "AVAILABLE" or capability is None or task["id"].endswith(".check"):
                ready.append(task["id"])
        print(json.dumps({
            "ready": ready,
            "resolve_unavailable": resolve,
            "stale_reports": stale,
            "in_progress": in_progress,
            "invalid_reports": invalid_reports,
            "completed": completed,
        }, indent=2))
        return
    if args.resolve_unavailable:
        if args.resolve_unavailable not in nodes:
            parser.error(f"Unknown task ID: {args.resolve_unavailable}")
        if args.resolve_unavailable.endswith(".check"):
            parser.error("review nodes must be assigned to an independent reviewer")
        try:
            output = resolve_unavailable(
                nodes[args.resolve_unavailable], graph, nodes, root, plan_bytes, task_hashes
            )
        except ValueError as error:
            parser.error(str(error))
        print(output.relative_to(root))
        return
    if args.claim:
        if args.claim not in nodes:
            parser.error(f"Unknown task ID: {args.claim}")
        task = nodes[args.claim]
        try:
            validate_dispatch(task, graph, nodes, root, False, task_hashes)
            packet = build_packet(task, graph, nodes, root, plan_bytes, task_hashes)
            output = root / task["output"]
            output.parent.mkdir(parents=True, exist_ok=True)
            with output.open("x", encoding="utf-8") as report:
                report.write(
                    "STATUS: IN_PROGRESS\n"
                    f"TASK_ID: {task['id']}\n"
                    f"TASK_SHA256: {task_hashes[task['id']]}\n"
                    f"PLAN_SHA256: {hashlib.sha256(plan_bytes).hexdigest()}\n"
                )
        except FileExistsError:
            parser.error(f"task already has a report or claim: {task['output']}")
        except ValueError as error:
            parser.error(str(error))
        print(json.dumps(packet, indent=2))
        return
    if args.node is None:
        parser.error("provide a task ID or use --list-ready")
    if args.node not in nodes:
        parser.error(f"Unknown task ID: {args.node}")
    task = nodes[args.node]
    if (root / task["output"]).exists() and not args.preview:
        parser.error(f"task already has a report or claim: {task['output']}")
    try:
        validate_dispatch(task, graph, nodes, root, args.preview, task_hashes)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(build_packet(task, graph, nodes, root, plan_bytes, task_hashes), indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, json.JSONDecodeError) as error:
        sys.exit(f"error: {error}")
