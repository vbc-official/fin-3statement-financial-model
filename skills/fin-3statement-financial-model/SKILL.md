---
name: fin-3statement-financial-model
description: >-
  Kích hoạt khi: Doanh nghiệp lập kế hoạch tài chính trung và dài hạn 3-5 năm phục vụ chiến lược mở rộng hoặc gọi vốn đầu tư. Xây dựng mô hình tài chính chuẩn mực liên kết động giữa 3 báo cáo: Kết quả kinh doanh (P&L), Bảng cân đối kế toán (Balance Sheet) và Lưu chuyển tiền tệ (Cash Flow) trong 3-5 năm để dự phóng tăng trưởng và nhu cầu vốn. Đầu ra: File Mô hình tài chính 3 báo cáo liên kết 3-5 năm (kèm số liệu lịch sử 2-3 năm).
---

# Xây dựng Mô hình tài chính 3 báo cáo liên kết (3-Statement Model)

> **Nhóm chuyên môn:** Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn | **Repository:** `vbc-official/fin-3statement-financial-model`

## 1. Khi nào kích hoạt
- Doanh nghiệp lập kế hoạch tài chính trung và dài hạn 3-5 năm phục vụ chiến lược mở rộng hoặc gọi vốn đầu tư.
- Cần kiểm tra tác động đồng thời của kế hoạch doanh thu, tồn kho, công nợ và vay nợ lên bảng cân đối và dòng tiền tương lai.
- Làm nền tảng đầu vào cho định giá doanh nghiệp DCF hoặc mô hình tài chính trình nhà đầu tư tổ chức.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Chuẩn mực Kế toán Việt Nam (VAS 21, VAS 24) và Thông tư 200/2014/TT-BTC về kết cấu 3 báo cáo tài chính.
- Chuẩn mực thiết kế mô hình tài chính quốc tế (FAST Standard / Wall Street Prep 3-Statement Modeling).
- Nguyên tắc cân bằng kế toán tuyệt đối: Tổng Tài sản = Tổng Nợ phải trả + Vốn chủ sở hữu tại mọi kỳ dự báo.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **BCTC lịch sử 2-3 năm** | Số liệu thực tế P&L và Bảng cân đối kế toán các năm quá khứ làm điểm neo (Historical Base). |
| **Động lực doanh thu & Chi phí** | Tốc độ tăng trưởng, sản lượng, giá bán, tỷ lệ giá vốn, chi phí bán hàng và quản lý theo tỷ lệ % hoặc định mức. |
| **Giả định vốn lưu động (NWC)** | Số ngày DSO (phải thu), DIO (tồn kho), DPO (phải trả) dự kiến cho các năm tương lai. |
| **Kế hoạch CapEx & Nợ vay** | Lịch đầu tư tài sản cố định, thời gian khấu hao, lịch trả nợ vay cũ và kế hoạch huy động vốn/chia cổ tức. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Chuẩn hóa dữ liệu lịch sử và tách tab Giả định (Assumptions)
  - Nhập dữ liệu 2-3 năm quá khứ vào các bảng P&L, Balance Sheet và tính các tỷ lệ lịch sử (Margins, DSO, DIO, DPO).
  - Tập trung toàn bộ biến số đầu vào vào một khu vực Giả định riêng (màu chữ xanh dương cho số nhập tay, đen cho công thức).

### Bước 2: Xây dựng các bảng tính phụ trợ (Supporting Schedules)
  - Lập Bảng khấu hao & CapEx (PPE Schedule): Số dư đầu kỳ + CapEx mới - Khấu hao = Số dư cuối kỳ.
  - Lập Bảng vốn lưu động (Working Capital Schedule) và Bảng lịch nợ vay & Lãi vay (Debt Schedule).

### Bước 3: Dự phóng Báo cáo Kết quả kinh doanh (Income Statement)
  - Dự phóng từ Doanh thu xuống EBITDA, trừ Khấu hao từ PPE Schedule ra EBIT.
  - Liên kết Chi phí lãi vay từ Debt Schedule, tính Thuế TNDN và Lợi nhuận sau thuế (Net Income).

### Bước 4: Lập Báo cáo Lưu chuyển tiền tệ (Cash Flow Statement - Gián tiếp)
  - Bắt đầu từ Lợi nhuận sau thuế, cộng Khấu hao và điều chỉnh biến động Vốn lưu động (CFO).
  - Liên kết CapEx vào dòng tiền Đầu tư (CFI) và vay/trả nợ ròng, tăng vốn, cổ tức vào dòng tiền Tài chính (CFF) để ra Tiền cuối kỳ.

### Bước 5: Hoàn thiện Bảng Cân đối kế toán và Kiểm tra cân bằng (Balance Check)
  - Liên kết Tiền cuối kỳ từ Cash Flow lên Balance Sheet; liên kết PPE, Phải thu, Tồn kho, Phải trả, Nợ vay và Lợi nhuận giữ lại.
  - Tạo dòng kiểm tra `Assets - (Liabilities + Equity) = 0` cho mọi năm dự phóng và xử lý vòng lặp lãi vay (Circularity Switch) an toàn.

## 5. Công thức & Quy tắc kiểm soát
- Tài sản = Nợ phải trả + Vốn chủ sở hữu (Balance Check bắt buộc bằng 0 tại tất cả các cột).
- Lợi nhuận giữ lại cuối kỳ = Lợi nhuận giữ lại đầu kỳ + Lợi nhuận sau thuế - Cổ tức đã chia.
- Tăng Tài sản ngắn hạn phi tiền mặt (Phải thu, Tồn kho) -> Giảm dòng tiền; Tăng Nợ phải trả ngắn hạn -> Tăng dòng tiền.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Bảng cân đối kế toán không cân (lệch số) do quên đưa một khoản mục trên Bảng cân đối vào Lưu chuyển tiền tệ hoặc ngược lại.
- [!] Nhập số cứng (Hardcode) xen kẽ vào công thức dự phóng khiến mô hình gãy liên kết khi chạy kịch bản.
- [!] Gây lỗi vòng lặp vô hạn (Circular Reference) khi tính lãi vay dựa trên số dư tiền/nợ cuối kỳ mà không có công tắc ngắt.

### Checklist đầu ra bắt buộc
- [ ] File Mô hình tài chính 3 báo cáo liên kết 3-5 năm (kèm số liệu lịch sử 2-3 năm).
- [ ] Các bảng phụ trợ đầy đủ: PPE/Khấu hao, Vốn lưu động (NWC) và Lịch nợ vay (Debt Schedule).
- [ ] Dòng kiểm tra Balance Check = 0 ở 100% các kỳ và Bộ chọn kịch bản (Scenario Selector: Base/Bull/Bear).
- [ ] Bảng tóm tắt các chỉ số tài chính trọng yếu (Margins, ROE, ROA, Debt/EBITDA, Cash Balance).
