#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
