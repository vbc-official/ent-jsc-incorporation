<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-jsc-incorporation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-jsc-incorporation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '003'
$SkillSlug = 'ent-jsc-incorporation'
$RepoUrl = 'https://github.com/vbc-official/ent-jsc-incorporation.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin Cổ đông sáng lập'; Detail = 'Tối thiểu 03 cá nhân hoặc tổ chức; cung cấp giấy tờ pháp lý, số lượng cổ phần đăng ký mua và loại cổ phần.' },
    @{ Field = 'Vốn điều lệ & Mệnh giá cổ phần'; Detail = 'Tổng vốn điều lệ dự kiến, mệnh giá mỗi cổ phần (mặc định 10.000 VNĐ/cổ phần nếu Điều lệ không quy định khác) và tổng số cổ phần.' },
    @{ Field = 'Mô hình quản trị'; Detail = 'Lựa chọn mô hình điểm a (có Ban kiểm soát) hoặc điểm b (không có Ban kiểm soát, có Ủy ban kiểm toán) tại Điều 137 Luật Doanh nghiệp.' },
    @{ Field = 'Tên, trụ sở và ngành nghề'; Detail = 'Tên công ty dự kiến, địa chỉ trụ sở hợp lệ, danh sách mã ngành VSIC cấp 4 và Người đại diện theo pháp luật.' }
)
$Checklist = @(
    'Giấy đề nghị đăng ký doanh nghiệp và Danh sách cổ đông sáng lập.',
    'Điều lệ Công ty Cổ phần hoàn chỉnh theo mô hình quản trị đã chọn.',
    'Biên bản họp HĐQT đầu tiên bầu Chủ tịch HĐQT và bổ nhiệm Giám đốc/Tổng giám đốc.',
    'Mẫu Sổ đăng ký cổ đông và Giấy chứng nhận sở hữu cổ phần.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thành lập Công ty Cổ phần'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
