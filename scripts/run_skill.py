#!/usr/bin/env python3
"""Python runner and input validator for ent-jsc-incorporation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "003",
  "slug": "ent-jsc-incorporation",
  "title": "Thành lập Công ty Cổ phần",
  "description": "Hướng dẫn thiết kế cơ cấu cổ đông sáng lập, phân loại cổ phần phổ thông và ưu đãi, soạn thảo Điều lệ và hoàn thiện hồ sơ thành lập Công ty Cổ phần theo Luật Doanh nghiệp.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin Cổ đông sáng lập",
      "detail": "Tối thiểu 03 cá nhân hoặc tổ chức; cung cấp giấy tờ pháp lý, số lượng cổ phần đăng ký mua và loại cổ phần."
    },
    {
      "field": "Vốn điều lệ & Mệnh giá cổ phần",
      "detail": "Tổng vốn điều lệ dự kiến, mệnh giá mỗi cổ phần (mặc định 10.000 VNĐ/cổ phần nếu Điều lệ không quy định khác) và tổng số cổ phần."
    },
    {
      "field": "Mô hình quản trị",
      "detail": "Lựa chọn mô hình điểm a (có Ban kiểm soát) hoặc điểm b (không có Ban kiểm soát, có Ủy ban kiểm toán) tại Điều 137 Luật Doanh nghiệp."
    },
    {
      "field": "Tên, trụ sở và ngành nghề",
      "detail": "Tên công ty dự kiến, địa chỉ trụ sở hợp lệ, danh sách mã ngành VSIC cấp 4 và Người đại diện theo pháp luật."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện cổ đông sáng lập và cấu trúc vốn",
      "actions": [
        "Đảm bảo có ít nhất 03 cổ đông sáng lập cùng nắm giữ ít nhất 20% tổng số cổ phần phổ thông được quyền chào bán tại thời điểm đăng ký.",
        "Tính toán chính xác số lượng cổ phần, mệnh giá và giá trị tương ứng bằng VNĐ."
      ]
    },
    {
      "stepTitle": "Lựa chọn mô hình quản trị và soạn Điều lệ Công ty Cổ phần",
      "actions": [
        "Xác định mô hình tổ chức quản lý (ĐHĐCĐ, HĐQT, Giám đốc/TGĐ và Ban kiểm soát hoặc thành viên độc lập HĐQT).",
        "Soạn thảo Điều lệ Công ty Cổ phần quy định rõ quyền hạn của ĐHĐCĐ, HĐQT và hạn chế chuyển nhượng của cổ đông sáng lập trong 3 năm đầu."
      ]
    },
    {
      "stepTitle": "Hoàn thiện biểu mẫu hồ sơ đăng ký doanh nghiệp",
      "actions": [
        "Lập Giấy đề nghị đăng ký doanh nghiệp Công ty Cổ phần và Danh sách cổ đông sáng lập.",
        "Lập Danh sách cổ đông là nhà đầu tư nước ngoài (nếu có) và văn bản ủy quyền thực hiện thủ tục."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ trực tuyến và nhận Giấy chứng nhận ĐKDN",
      "actions": [
        "Kê khai và đính kèm bản scan đầy đủ chữ ký trên Cổng thông tin quốc gia về đăng ký doanh nghiệp.",
        "Nhận kết quả và kiểm tra thông tin trên Giấy chứng nhận ĐKDN."
      ]
    },
    {
      "stepTitle": "Thiết lập Sổ đăng ký cổ đông và nghĩa vụ thanh toán cổ phần",
      "actions": [
        "Thanh toán đủ số cổ phần đã đăng ký mua trong vòng 90 ngày kể từ ngày được cấp Giấy chứng nhận ĐKDN.",
        "Lập Sổ đăng ký cổ đông, phát hành cổ phiếu/giấy chứng nhận sở hữu cổ phần và hoàn tất khai thuế ban đầu."
      ]
    }
  ],
  "rules": [
    "Công thức vốn điều lệ: Vốn điều lệ = Tổng số cổ phần đã bán x Mệnh giá cổ phần (thông thường 10.000 VNĐ).",
    "Tỷ lệ tối thiểu của cổ đông sáng lập: Phải cùng nhau đăng ký mua ít nhất 20% tổng số cổ phần phổ thông được quyền chào bán khi đăng ký thành lập.",
    "Hạn chế chuyển nhượng: Trong 03 năm đầu kể từ ngày cấp ĐKDN, cổ phần phổ thông của cổ đông sáng lập chỉ được chuyển nhượng cho người không phải cổ đông sáng lập nếu được ĐHĐCĐ chấp thuận."
  ],
  "pitfalls": [
    "Quên điều kiện tối thiểu 03 cổ đông khi thành lập hoặc nhầm lẫn giữa cổ đông sáng lập và cổ đông phổ thông.",
    "Không tách bạch cổ phần phổ thông và cổ phần ưu đãi biểu quyết khi khai trên Giấy đề nghị.",
    "Chưa lập Sổ đăng ký cổ đông và không tổ chức họp HĐQT bầu Chủ tịch HĐQT ngay sau khi thành lập."
  ],
  "checklist": [
    "Giấy đề nghị đăng ký doanh nghiệp và Danh sách cổ đông sáng lập.",
    "Điều lệ Công ty Cổ phần hoàn chỉnh theo mô hình quản trị đã chọn.",
    "Biên bản họp HĐQT đầu tiên bầu Chủ tịch HĐQT và bổ nhiệm Giám đốc/Tổng giám đốc.",
    "Mẫu Sổ đăng ký cổ đông và Giấy chứng nhận sở hữu cổ phần."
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
