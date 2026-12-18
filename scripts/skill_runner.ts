import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
