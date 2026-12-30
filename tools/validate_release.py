#!/usr/bin/env python3
import csv
import hashlib
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []


def require(condition, message):
    if not condition:
        errors.append(message)


def load_json(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def require_label(value, context):
    require(isinstance(value, dict) and set(value) == {"en", "zh-CN"}, f"invalid bilingual label: {context}")
    if isinstance(value, dict):
        for language in ("en", "zh-CN"):
            require(isinstance(value.get(language), str) and bool(value[language].strip()), f"empty bilingual label: {context} {language}")


benchmark = load_json("benchmark/benchmark.json")
tasks = load_json("benchmark/tasks.json")
metrics = load_json("benchmark/metrics.json")
require(benchmark["release_version"] == "v1.0.0", "invalid release version")
require(benchmark["model_version_count"] == 49, "invalid model version count")
require(benchmark["leaderboard_entry_count"] == 75, "invalid leaderboard entry count")
require(set(tasks) == {"T+96", "D+7", "D+40"}, "invalid task definitions")
for task_id, task in tasks.items():
    for field in ("name", "target", "platform_history_input", "granularity_label"):
        require_label(task.get(field), f"tasks.{task_id}.{field}")
for field in ("sample_unit_label", "aggregation_label", "excluded_points_label", "failure_rule_label", "accuracy_sample_scope_label", "error_metric_sample_scope_label"):
    require_label(metrics.get(field), f"metrics.{field}")
require(metrics.get("accuracy_sample_scope") == "all_samples_including_failures", "invalid accuracy sample scope")
require(metrics.get("error_metric_sample_scope") == "samples_with_valid_prediction_pairs", "invalid error metric sample scope")
require_label(metrics["primary_metric"].get("sample_formula"), "metrics.primary_metric.sample_formula")
require_label(metrics["primary_metric"].get("leaderboard_formula"), "metrics.primary_metric.leaderboard_formula")
require(metrics["primary_metric"]["name"] == "accuracy", "invalid primary metric")

models = load_json("manifests/models.json")
require(len(models) == 49, f"expected 49 model versions, got {len(models)}")
ids = {model["eval_version_id"] for model in models}
require(len(ids) == 49, "duplicate model version identifiers")
require(len([path for path in (ROOT / "model_cards").glob("*.md") if not path.name.endswith(".zh-CN.md")]) == 50, "expected 49 English model cards plus index.md")
require(len(list((ROOT / "model_cards").glob("*.zh-CN.md"))) == 50, "expected 49 Chinese model cards plus index.zh-CN.md")
require(len(list((ROOT / "configs").glob("*.json"))) == 49, "expected 49 configs")

model_configs = {}
for model in models:
    eval_id = model["eval_version_id"]
    expected_cards = {"en": f"model_cards/{eval_id}.md", "zh-CN": f"model_cards/{eval_id}.zh-CN.md"}
    require(model["model_card"] == expected_cards, f"invalid model card paths: {eval_id}")
    require(model["config"] == f"configs/{eval_id}.json", f"invalid config path: {eval_id}")
    for language, card_path in model["model_card"].items():
        require((ROOT / card_path).is_file(), f"missing {language} model card: {eval_id}")
    require((ROOT / model["config"]).is_file(), f"missing config: {eval_id}")
    config = load_json(model["config"])
    model_configs[eval_id] = config
    require(config["eval_version_id"] == eval_id, f"config ID mismatch: {eval_id}")
    require(config == model, f"config/model manifest mismatch: {eval_id}")
    implementation = config["implementation"]
    if config["architecture"] == "LSTM":
        require(implementation.get("source") == "custom_pytorch", f"LSTM must be identified as custom PyTorch: {eval_id}")
        require(implementation.get("framework") == "PyTorch", f"invalid LSTM framework: {eval_id}")
        require("upstream" not in implementation and "upstream_commit" not in implementation, f"LSTM incorrectly linked to TSLib upstream: {eval_id}")
    elif config["category"] == "deep_time_series_network":
        require(implementation.get("upstream_commit") == "4e938a1767106324dd753b2a44832bf870a0252e", f"invalid TSLib upstream commit: {eval_id}")
    for field in ("category_label", "covariates_label", "training_paradigm_label", "key_config"):
        require_label(config.get(field), f"{eval_id}.{field}")
    if "weather_feature_label" in config:
        require_label(config["weather_feature_label"], f"{eval_id}.weather_feature_label")

result_counts = {}
report = (ROOT / "docs/technical-report.zh-CN.md").read_text(encoding="utf-8")
report_en = (ROOT / "docs/technical-report.md").read_text(encoding="utf-8")
round_readme = (ROOT / "results/2026-12/README.zh-CN.md").read_text(encoding="utf-8")
round_readme_en = (ROOT / "results/2026-12/README.md").read_text(encoding="utf-8")
evaluation = load_json("results/2026-12/evaluation.json")
require(evaluation["evaluation_id"] == "2026-12", "invalid evaluation round ID")
require_label(evaluation.get("name"), "evaluation.name")
require(evaluation["benchmark_version"] == benchmark["release_version"], "evaluation benchmark version mismatch")
require(evaluation["leaderboard_entry_count"] == 75, "invalid evaluation round entry count")
for task in ("d7", "d40", "t96"):
    with (ROOT / f"results/2026-12/{task}.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    require(len(rows) == 25, f"{task}: expected 25 rows, got {len(rows)}")
    require({int(row["rank"]) for row in rows} == set(range(1, 26)), f"{task}: invalid ranks")
    require(all(row["eval_version_id"] in ids for row in rows), f"{task}: unknown model version")
    require(all(row["unit"] == ("MW" if task == "t96" else "10^4 kWh") for row in rows), f"{task}: invalid unit")
    for row in rows:
        result_counts[row["eval_version_id"]] = result_counts.get(row["eval_version_id"], 0) + 1
        config = model_configs[row["eval_version_id"]]
        require(row["covariates"] == config["covariates"], f"CSV covariate code mismatch: {row['eval_version_id']} {task}")
        require(row["category"] == config["category"], f"CSV category code mismatch: {row['eval_version_id']} {task}")
        require(row["training"] == config["training_paradigm"], f"CSV training code mismatch: {row['eval_version_id']} {task}")
        require(row["key_config"] == config["key_config"]["en"], f"CSV key configuration mismatch: {row['eval_version_id']} {task}")
        card = (ROOT / f"model_cards/{row['eval_version_id']}.zh-CN.md").read_text(encoding="utf-8")
        card_en = (ROOT / f"model_cards/{row['eval_version_id']}.md").read_text(encoding="utf-8")
        task_label = {"d7": "D+7", "d40": "D+40", "t96": "T+96"}[task]
        require(f"| {task_label} | {row['rank']} |" in card, f"Chinese model card result missing: {row['eval_version_id']} {task}")
        require(f"| {task_label} | {row['rank']} |" in card_en, f"English model card result missing: {row['eval_version_id']} {task}")
        expected_report_row = (
            f"| {row['rank']} | [{row['model']}](../model_cards/{row['eval_version_id']}.zh-CN.md) | "
            f"{row['parameter_count']} | {config['covariates_label']['zh-CN']} | {config['category_label']['zh-CN']} | {row['accuracy_pct']}% | "
            f"{row['mae']} / {row['rmse']} | {row['weighted_accuracy_pct']}% | {row['evaluation_date']} |"
        )
        require(expected_report_row in report, f"Chinese technical report result mismatch: {row['eval_version_id']} {task}")
        expected_report_row_en = (
            f"| {row['rank']} | [{row['model']}](../model_cards/{row['eval_version_id']}.md) | "
            f"{row['parameter_count']} | {config['covariates_label']['en']} | {config['category_label']['en']} | "
            f"{row['accuracy_pct']}% | {row['mae']} / {row['rmse']} | {row['weighted_accuracy_pct']}% | {row['evaluation_date']} |"
        )
        require(expected_report_row_en in report_en, f"English technical report result mismatch: {row['eval_version_id']} {task}")
        expected_round_row = (
            f"| {row['rank']} | [{row['model']}](../../model_cards/{row['eval_version_id']}.zh-CN.md) | "
            f"{row['parameter_count']} | {config['covariates_label']['zh-CN']} | {config['category_label']['zh-CN']} | "
            f"{row['accuracy_pct']}% | {row['mae']} / {row['rmse']} | {row['weighted_accuracy_pct']}% | {row['evaluation_date']} |"
        )
        require(expected_round_row in round_readme, f"Chinese evaluation round result mismatch: {row['eval_version_id']} {task}")
        expected_round_row_en = (
            f"| {row['rank']} | [{row['model']}](../../model_cards/{row['eval_version_id']}.md) | "
            f"{row['parameter_count']} | {config['covariates_label']['en']} | {config['category_label']['en']} | "
            f"{row['accuracy_pct']}% | {row['mae']} / {row['rmse']} | {row['weighted_accuracy_pct']}% | {row['evaluation_date']} |"
        )
        require(expected_round_row_en in round_readme_en, f"English evaluation round result mismatch: {row['eval_version_id']} {task}")
require(len(result_counts) == 49 and sum(result_counts.values()) == 75, "invalid model card result coverage")

weight_files = sorted((ROOT / "manifests/weights").glob("*.json"))
require(len(weight_files) == 16, f"expected 16 weight manifests, got {len(weight_files)}")
verified_total = 0
non_scored_total = 0
for path in weight_files:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    eval_id = manifest["eval_version_id"]
    require(eval_id in ids, f"unknown weight manifest model: {eval_id}")
    require(path.name == f"{eval_id}.json", f"weight manifest filename mismatch: {eval_id}")
    anonymization = manifest.get("anonymization", {})
    require(anonymization.get("region_identifiers") == "pseudonymized", f"regions not pseudonymized: {eval_id}")
    require(anonymization.get("file_paths") == "public_aliases", f"weight paths are not public aliases: {eval_id}")
    require_label(anonymization.get("label"), f"{eval_id}.anonymization.label")
    require(manifest["verified_file_count"] == manifest["expected_file_count"], f"incomplete weights: {eval_id}")
    require(manifest.get("leaderboard_region_count") == 9, f"invalid leaderboard region count: {eval_id}")
    manifest_regions = {item["region"] for segment in manifest["segments"] for item in segment["files"]}
    require(manifest.get("artifact_region_count") == len(manifest_regions) == 9, f"artifact region count mismatch: {eval_id}")
    require_label(manifest.get("artifact_scope_label"), f"{eval_id}.artifact_scope_label")
    expected_count = 27 if "-T96-" in eval_id else 63
    require(manifest["expected_file_count"] == expected_count, f"invalid scored artifact count: {eval_id}")
    non_scored_total += int(manifest.get("non_scored_artifact_count", 0))
    files = []
    for segment in manifest["segments"]:
        require(segment["status"] == "verified", f"unverified segment: {eval_id}")
        files.extend(segment["files"])
    require(len(files) == manifest["expected_file_count"], f"invalid weight file count: {eval_id}")
    require(all(re.fullmatch(r"[0-9a-f]{64}", item.get("sha256", "")) for item in files), f"invalid weight SHA256: {eval_id}")
    for item in files:
        require(re.fullmatch(r"R\d{2}", item.get("region", "")) is not None, f"non-anonymous region identifier: {eval_id}")
        require(item.get("file", "").endswith(f"_{item.get('region', '')}.pt"), f"weight alias/region mismatch: {eval_id}")
        require_label(item.get("region_label"), f"{eval_id} region label")
        if isinstance(item.get("region_label"), dict):
            require(item["region_label"]["zh-CN"] == f"区域{item['region']}", f"region label mismatch: {eval_id}")
    verified_total += manifest["verified_file_count"]
require(verified_total == 720, f"expected 720 verified scored-region weights, got {verified_total}")
require(non_scored_total == 24, f"expected 24 controlled non-scored artifacts, got {non_scored_total}")

code_snapshot = load_json("manifests/tslib-code-snapshot.json")
require_label(code_snapshot.get("disclosure"), "tslib-code-snapshot.disclosure")
require(len(code_snapshot["files"]) == code_snapshot["code_file_count"], "code snapshot file count mismatch")
require(re.fullmatch(r"[0-9a-f]{64}", code_snapshot["code_snapshot_sha256"]) is not None, "invalid code snapshot SHA256")
require(len(code_snapshot["training_assets"]) == 3, "invalid training asset count")
require(code_snapshot["code_snapshot_id"] == "PTSB-TSLIB-CODE-202612-v1", "invalid TSLib implementation version")
require(code_snapshot["upstream_commit"] == "4e938a1767106324dd753b2a44832bf870a0252e", "invalid TSLib upstream commit")
require(code_snapshot["upstream_verification"]["matched_file_count"] == 368, "incomplete TSLib upstream verification")
require(code_snapshot["upstream_verification"]["mismatched_file_count"] == 0, "TSLib upstream verification mismatch")

official = load_json("manifests/official-weights.json")
require(len(official["models"]) == 5, "expected 5 official pretrained weight identities")
for model in official["models"]:
    require(re.fullmatch(r"[0-9a-f]{40}", model["revision"]) is not None, f"invalid official revision: {model['name']}")
    require(model["revision"] in report, f"official revision missing from Chinese technical report: {model['name']}")
    require(model["revision"] in report_en, f"official revision missing from English technical report: {model['name']}")
for formula in ("a_{it}=\\max", "MAE_i=", "RMSE_i=", "A_w=\\frac"):
    require(formula in report, f"missing metric formula in Chinese report: {formula}")
    require(formula in report_en, f"missing metric formula in English report: {formula}")
for readme_path, report_text, language in (("README.md", report_en, "English"), ("README.zh-CN.md", report, "Chinese")):
    readme_diagrams = re.findall(r"```mermaid\n(.*?)```", (ROOT / readme_path).read_text(encoding="utf-8"), re.S)
    report_diagrams = re.findall(r"```mermaid\n(.*?)```", report_text, re.S)
    require(len(readme_diagrams) == len(report_diagrams) == 1, f"invalid Mermaid diagram count: {language}")
    if len(readme_diagrams) == len(report_diagrams) == 1:
        require(readme_diagrams[0].strip() == report_diagrams[0].strip(), f"README flowchart differs from technical report: {language}")

request = load_json("examples/request.json")
require(request["inputData"][0]["orgNo"] == "ORG_DEMO", "request example contains a non-anonymous organization identifier")
response_specs = (
    ("response.json", 96, datetime(2026, 3, 2), timedelta(minutes=15)),
    ("response-d7.json", 7, datetime(2026, 3, 2), timedelta(days=1)),
    ("response-d40.json", 40, datetime(2026, 3, 2), timedelta(days=1)),
)
for filename, expected_count, start, step in response_specs:
    response = load_json(f"examples/{filename}")
    points = response["data"]["result"][0]["data"]
    require(response["data"]["result"][0]["orgNo"] == "ORG_DEMO", f"{filename}: non-anonymous organization identifier")
    require(len(points) == expected_count, f"{filename}: expected {expected_count} prediction points, got {len(points)}")
    expected_times = [(start + step * i).strftime("%Y%m%d%H%M") for i in range(expected_count)]
    require([point["time"] for point in points] == expected_times, f"{filename}: prediction timestamps are incomplete or non-contiguous")

localized_documents = {
    "README.md": "README.zh-CN.md",
    "CHANGELOG.md": "CHANGELOG.zh-CN.md",
    "docs/technical-report.md": "docs/technical-report.zh-CN.md",
    "examples/README.md": "examples/README.zh-CN.md",
    "results/README.md": "results/README.zh-CN.md",
    "results/2026-12/README.md": "results/2026-12/README.zh-CN.md",
    "model_cards/index.md": "model_cards/index.zh-CN.md",
}
for card in (ROOT / "model_cards").glob("PTSB-*.md"):
    if not card.name.endswith(".zh-CN.md"):
        relative = str(card.relative_to(ROOT))
        localized_documents[relative] = relative[:-3] + ".zh-CN.md"
for default_document, chinese_document in localized_documents.items():
    require((ROOT / default_document).is_file(), f"missing English document: {default_document}")
    require((ROOT / chinese_document).is_file(), f"missing Chinese document: {chinese_document}")

for path in ROOT.rglob("*.md"):
    text = path.read_text(encoding="utf-8")
    source_language = "zh-CN" if path.name.endswith(".zh-CN.md") else "en"
    for label, link in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text):
        if re.match(r"^[a-z]+://", link) or link.startswith("#"):
            continue
        target = (path.parent / link.split("#")[0]).resolve()
        require(target.exists(), f"broken relative link in {path.relative_to(ROOT)}: {link}")
        try:
            target_relative = str(target.relative_to(ROOT))
        except ValueError:
            continue
        if target_relative not in localized_documents:
            continue
        expected_target = target_relative if source_language == "en" else localized_documents[target_relative]
        if label in ("中文", "English") and target_relative != expected_target:
            continue
        require(target_relative == expected_target, f"cross-language link in {path.relative_to(ROOT)}: {link}; expected {expected_target}")

require(not list((ROOT / "results").rglob("*.html")) and not list((ROOT / "results").rglob("*.htm")), "HTML files are not allowed in results")

for path in ROOT.rglob("*"):
    if path.resolve() == Path(__file__).resolve() or not path.is_file() or ".git" in path.relative_to(ROOT).parts:
        continue
    text = path.read_text(encoding="utf-8", errors="ignore")
    for pattern in (r"/home/danny", r"/root/", r"root@", r"connect\.west", r"eval_center_root_pass", r"BEGIN (RSA |OPENSSH )?PRIVATE KEY"):
        require(re.search(pattern, text) is None, f"sensitive/internal content in {path.relative_to(ROOT)}: {pattern}")

checksum_path = ROOT / "SHA256SUMS"
require(checksum_path.is_file(), "missing SHA256SUMS")
if checksum_path.is_file():
    expected_files = {str(path.relative_to(ROOT)) for path in ROOT.rglob("*") if path.is_file() and path.name != "SHA256SUMS" and ".git" not in path.relative_to(ROOT).parts}
    actual_files = set()
    for line in checksum_path.read_text(encoding="utf-8").splitlines():
        digest, relative = line.split("  ", 1)
        actual_files.add(relative)
        path = ROOT / relative
        require(path.is_file(), f"checksum file missing: {relative}")
        if path.is_file():
            require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"checksum mismatch: {relative}")
    require(actual_files == expected_files, "SHA256SUMS file coverage mismatch")

if errors:
    for error in errors:
        print(f"ERROR: {error}")
    raise SystemExit(f"release validation failed: {len(errors)} error(s)")

print("release validation passed: v1.0.0, 49 model versions, 75 leaderboard rows, 720 scored-region weights, complete SHA256SUMS")
