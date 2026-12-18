#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="236"
SKILL_SLUG="fin-3statement-financial-model"
REPO_URL="https://github.com/vbc-official/fin-3statement-financial-model.git"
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
  printf '  - %s: %s\n' "BCTC lịch sử 2-3 năm" "Số liệu thực tế P&L và Bảng cân đối kế toán các năm quá khứ làm điểm neo (Historical Base)."
  printf '  - %s: %s\n' "Động lực doanh thu & Chi phí" "Tốc độ tăng trưởng, sản lượng, giá bán, tỷ lệ giá vốn, chi phí bán hàng và quản lý theo tỷ lệ % hoặc định mức."
  printf '  - %s: %s\n' "Giả định vốn lưu động (NWC)" "Số ngày DSO (phải thu), DIO (tồn kho), DPO (phải trả) dự kiến cho các năm tương lai."
  printf '  - %s: %s\n' "Kế hoạch CapEx & Nợ vay" "Lịch đầu tư tài sản cố định, thời gian khấu hao, lịch trả nợ vay cũ và kế hoạch huy động vốn/chia cổ tức."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] File Mô hình tài chính 3 báo cáo liên kết 3-5 năm (kèm số liệu lịch sử 2-3 năm)."
  printf '%s\n' "2. [ ] Các bảng phụ trợ đầy đủ: PPE/Khấu hao, Vốn lưu động (NWC) và Lịch nợ vay (Debt Schedule)."
  printf '%s\n' "3. [ ] Dòng kiểm tra Balance Check = 0 ở 100% các kỳ và Bộ chọn kịch bản (Scenario Selector: Base/Bull/Bear)."
  printf '%s\n' "4. [ ] Bảng tóm tắt các chỉ số tài chính trọng yếu (Margins, ROE, ROA, Debt/EBITDA, Cash Balance)."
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
