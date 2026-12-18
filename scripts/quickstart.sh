#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="003"
SKILL_SLUG="ent-jsc-incorporation"
REPO_URL="https://github.com/vbc-official/ent-jsc-incorporation.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin Cổ đông sáng lập" "Tối thiểu 03 cá nhân hoặc tổ chức; cung cấp giấy tờ pháp lý, số lượng cổ phần đăng ký mua và loại cổ phần."
  printf '  - %s: %s\n' "Vốn điều lệ & Mệnh giá cổ phần" "Tổng vốn điều lệ dự kiến, mệnh giá mỗi cổ phần (mặc định 10.000 VNĐ/cổ phần nếu Điều lệ không quy định khác) và tổng số cổ phần."
  printf '  - %s: %s\n' "Mô hình quản trị" "Lựa chọn mô hình điểm a (có Ban kiểm soát) hoặc điểm b (không có Ban kiểm soát, có Ủy ban kiểm toán) tại Điều 137 Luật Doanh nghiệp."
  printf '  - %s: %s\n' "Tên, trụ sở và ngành nghề" "Tên công ty dự kiến, địa chỉ trụ sở hợp lệ, danh sách mã ngành VSIC cấp 4 và Người đại diện theo pháp luật."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Giấy đề nghị đăng ký doanh nghiệp và Danh sách cổ đông sáng lập."
  printf '%s\n' "2. [ ] Điều lệ Công ty Cổ phần hoàn chỉnh theo mô hình quản trị đã chọn."
  printf '%s\n' "3. [ ] Biên bản họp HĐQT đầu tiên bầu Chủ tịch HĐQT và bổ nhiệm Giám đốc/Tổng giám đốc."
  printf '%s\n' "4. [ ] Mẫu Sổ đăng ký cổ đông và Giấy chứng nhận sở hữu cổ phần."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
