#!/usr/bin/env bash
# Batch runner for Docling parses based on data/pdf_manifest.csv manifest.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MANIFEST="${ROOT_DIR}/data/pdf_manifest.csv"
CONFIG="${ROOT_DIR}/docling_config.yaml"
OUTPUT_ROOT="${ROOT_DIR}/data/docling_out"
RUN_LOG="${ROOT_DIR}/evidence_logs/docling_runs.csv"
SOURCE_ROOT="${SOURCE_ROOT:-${ROOT_DIR}/../research}"
DOCLING_VERBOSE_LEVEL="${DOCLING_VERBOSE_LEVEL:-2}"
DOCLING_TIMEOUT="${DOCLING_TIMEOUT:-0}"

if ! command -v docling >/dev/null 2>&1; then
  echo "docling CLI not found in PATH. Activate the virtual environment first." >&2
  exit 1
fi

if [[ ! -f "${MANIFEST}" ]]; then
  echo "Manifest not found at ${MANIFEST}." >&2
  exit 1
fi

iso_now() {
  if date -u +"%Y-%m-%dT%H:%M:%SZ" >/dev/null 2>&1; then
    date -u +"%Y-%m-%dT%H:%M:%SZ"
  else
    # Fallback for environments without GNU date
    python - <<'PYCODE'
from datetime import datetime, timezone
print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
PYCODE
  fi
}

RUN_ID="$(date -u +"%Y%m%d%H%M%S")"
START_TIME="$(iso_now)"
echo "Starting Docling batch run ${RUN_ID} at ${START_TIME}" >&2

mkdir -p "${OUTPUT_ROOT}"

# Ensure run log has a header
if [[ ! -s "${RUN_LOG}" ]]; then
  echo "run_id,start_time,end_time,pdf_path,status,notes" >"${RUN_LOG}"
fi

while IFS=, read -r folder relative_path doi title last_modified status; do
  # Skip header or empty lines
  if [[ "${folder}" == "folder" ]] || [[ -z "${folder}" ]]; then
    continue
  fi

  rel_path_trimmed="${relative_path}";
  rel_path_trimmed="${rel_path_trimmed%\r}"
  rel_path_trimmed="${rel_path_trimmed%\n}"

  candidate_local="${ROOT_DIR}/data/pdf_raw/${rel_path_trimmed}"
  candidate_source="${SOURCE_ROOT}/${rel_path_trimmed}"

  if [[ -f "${candidate_local}" ]]; then
    input_path="${candidate_local}"
  elif [[ -f "${candidate_source}" ]]; then
    input_path="${candidate_source}"
  else
    echo "WARN: Skipping ${rel_path_trimmed} (file not found in pdf_raw or SOURCE_ROOT)" >&2
    echo "${RUN_ID},${START_TIME},,${rel_path_trimmed},missing_file,missing from pdf_raw or SOURCE_ROOT" >>"${RUN_LOG}"
    continue
  fi

  base_name="$(basename "${input_path}")"
  stem="${base_name%.*}"
  output_dir="${OUTPUT_ROOT}/${stem}"
  mkdir -p "${output_dir}"

  verbose_args=()
  for ((i = 0; i < DOCLING_VERBOSE_LEVEL; i++)); do
    verbose_args+=("-v")
  done

  echo "[$(iso_now)] Parsing ${input_path} -> ${output_dir}" >&2
  echo "[$(iso_now)]   Command: docling ${verbose_args[*]} --to json --to doctags --to md --no-ocr --output \"${output_dir}\" \"${input_path}\"" >&2

  start_doc_seconds=$SECONDS
  timeout_args=()
  if [[ "${DOCLING_TIMEOUT}" -gt 0 ]]; then
    timeout_args=(timeout "${DOCLING_TIMEOUT}")
    echo "[$(iso_now)]   Applying timeout ${DOCLING_TIMEOUT}s" >&2
  fi

  if "${timeout_args[@]}" docling "${verbose_args[@]}" --to json --to doctags --to md --no-ocr --output "${output_dir}" "${input_path}"; then
    END_TIME="$(iso_now)"
    elapsed=$((SECONDS - start_doc_seconds))
    echo "[$(iso_now)]   Completed ${input_path} in ${elapsed}s" >&2
    echo "${RUN_ID},${START_TIME},${END_TIME},${input_path},success," >>"${RUN_LOG}"
  else
    END_TIME="$(iso_now)"
    elapsed=$((SECONDS - start_doc_seconds))
    echo "[$(iso_now)]   FAILED ${input_path} after ${elapsed}s" >&2
    status_note="docling parse error"
    if [[ "${DOCLING_TIMEOUT}" -gt 0 ]]; then
      status_note="${status_note} (timeout ${DOCLING_TIMEOUT}s)"
    fi
    echo "${RUN_ID},${START_TIME},${END_TIME},${input_path},failed,${status_note}" >>"${RUN_LOG}"
  fi

done <"${MANIFEST}"

echo "Completed Docling batch run ${RUN_ID}" >&2
