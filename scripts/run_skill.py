#!/usr/bin/env python3
"""Python runner and input validator for fin-3statement-financial-model."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "236",
  "slug": "fin-3statement-financial-model",
  "title": "Xây dựng Mô hình tài chính 3 báo cáo liên kết (3-Statement Model)",
  "description": "Xây dựng mô hình tài chính chuẩn mực liên kết động giữa 3 báo cáo: Kết quả kinh doanh (P&L), Bảng cân đối kế toán (Balance Sheet) và Lưu chuyển tiền tệ (Cash Flow) trong 3-5 năm để dự phóng tăng trưởng và nhu cầu vốn.",
  "category": "Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "BCTC lịch sử 2-3 năm",
      "detail": "Số liệu thực tế P&L và Bảng cân đối kế toán các năm quá khứ làm điểm neo (Historical Base)."
    },
    {
      "field": "Động lực doanh thu & Chi phí",
      "detail": "Tốc độ tăng trưởng, sản lượng, giá bán, tỷ lệ giá vốn, chi phí bán hàng và quản lý theo tỷ lệ % hoặc định mức."
    },
    {
      "field": "Giả định vốn lưu động (NWC)",
      "detail": "Số ngày DSO (phải thu), DIO (tồn kho), DPO (phải trả) dự kiến cho các năm tương lai."
    },
    {
      "field": "Kế hoạch CapEx & Nợ vay",
      "detail": "Lịch đầu tư tài sản cố định, thời gian khấu hao, lịch trả nợ vay cũ và kế hoạch huy động vốn/chia cổ tức."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn hóa dữ liệu lịch sử và tách tab Giả định (Assumptions)",
      "actions": [
        "Nhập dữ liệu 2-3 năm quá khứ vào các bảng P&L, Balance Sheet và tính các tỷ lệ lịch sử (Margins, DSO, DIO, DPO).",
        "Tập trung toàn bộ biến số đầu vào vào một khu vực Giả định riêng (màu chữ xanh dương cho số nhập tay, đen cho công thức)."
      ]
    },
    {
      "stepTitle": "Xây dựng các bảng tính phụ trợ (Supporting Schedules)",
      "actions": [
        "Lập Bảng khấu hao & CapEx (PPE Schedule): Số dư đầu kỳ + CapEx mới - Khấu hao = Số dư cuối kỳ.",
        "Lập Bảng vốn lưu động (Working Capital Schedule) và Bảng lịch nợ vay & Lãi vay (Debt Schedule)."
      ]
    },
    {
      "stepTitle": "Dự phóng Báo cáo Kết quả kinh doanh (Income Statement)",
      "actions": [
        "Dự phóng từ Doanh thu xuống EBITDA, trừ Khấu hao từ PPE Schedule ra EBIT.",
        "Liên kết Chi phí lãi vay từ Debt Schedule, tính Thuế TNDN và Lợi nhuận sau thuế (Net Income)."
      ]
    },
    {
      "stepTitle": "Lập Báo cáo Lưu chuyển tiền tệ (Cash Flow Statement - Gián tiếp)",
      "actions": [
        "Bắt đầu từ Lợi nhuận sau thuế, cộng Khấu hao và điều chỉnh biến động Vốn lưu động (CFO).",
        "Liên kết CapEx vào dòng tiền Đầu tư (CFI) và vay/trả nợ ròng, tăng vốn, cổ tức vào dòng tiền Tài chính (CFF) để ra Tiền cuối kỳ."
      ]
    },
    {
      "stepTitle": "Hoàn thiện Bảng Cân đối kế toán và Kiểm tra cân bằng (Balance Check)",
      "actions": [
        "Liên kết Tiền cuối kỳ từ Cash Flow lên Balance Sheet; liên kết PPE, Phải thu, Tồn kho, Phải trả, Nợ vay và Lợi nhuận giữ lại.",
        "Tạo dòng kiểm tra `Assets - (Liabilities + Equity) = 0` cho mọi năm dự phóng và xử lý vòng lặp lãi vay (Circularity Switch) an toàn."
      ]
    }
  ],
  "rules": [
    "Tài sản = Nợ phải trả + Vốn chủ sở hữu (Balance Check bắt buộc bằng 0 tại tất cả các cột).",
    "Lợi nhuận giữ lại cuối kỳ = Lợi nhuận giữ lại đầu kỳ + Lợi nhuận sau thuế - Cổ tức đã chia.",
    "Tăng Tài sản ngắn hạn phi tiền mặt (Phải thu, Tồn kho) -> Giảm dòng tiền; Tăng Nợ phải trả ngắn hạn -> Tăng dòng tiền."
  ],
  "pitfalls": [
    "Bảng cân đối kế toán không cân (lệch số) do quên đưa một khoản mục trên Bảng cân đối vào Lưu chuyển tiền tệ hoặc ngược lại.",
    "Nhập số cứng (Hardcode) xen kẽ vào công thức dự phóng khiến mô hình gãy liên kết khi chạy kịch bản.",
    "Gây lỗi vòng lặp vô hạn (Circular Reference) khi tính lãi vay dựa trên số dư tiền/nợ cuối kỳ mà không có công tắc ngắt."
  ],
  "checklist": [
    "File Mô hình tài chính 3 báo cáo liên kết 3-5 năm (kèm số liệu lịch sử 2-3 năm).",
    "Các bảng phụ trợ đầy đủ: PPE/Khấu hao, Vốn lưu động (NWC) và Lịch nợ vay (Debt Schedule).",
    "Dòng kiểm tra Balance Check = 0 ở 100% các kỳ và Bộ chọn kịch bản (Scenario Selector: Base/Bull/Bear).",
    "Bảng tóm tắt các chỉ số tài chính trọng yếu (Margins, ROE, ROA, Debt/EBITDA, Cash Balance)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
