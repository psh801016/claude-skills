param([switch]$Machine)
# 나눔바른고딕(네이버 공식 zip) 완전 설치. 기본=사용자(Adobe\Fonts + 사용자 글꼴 + HKCU + WM_FONTCHANGE), -Machine=C:\Windows\Fonts + HKLM(관리자)
$src = Join-Path $PSScriptRoot 'x'
Add-Type -AssemblyName PresentationCore
Add-Type @'
using System; using System.Runtime.InteropServices;
public static class FontApi {
  [DllImport("gdi32.dll", CharSet=CharSet.Unicode)] public static extern int AddFontResourceW(string f);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr SendMessageTimeoutW(IntPtr h, uint m, IntPtr w, IntPtr l, uint f, uint t, out IntPtr r);
}
'@
$adobe = Join-Path $env:APPDATA 'Adobe\Fonts'; New-Item -ItemType Directory -Force $adobe | Out-Null
$userDir = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows\Fonts'; New-Item -ItemType Directory -Force $userDir | Out-Null
foreach ($f in Get-ChildItem $src -File) {
  $gtf = New-Object System.Windows.Media.GlyphTypeface ([uri]$f.FullName)
  $fam = $gtf.Win32FamilyNames['en-US']; $sty = $gtf.Win32FaceNames['en-US']
  $kind = if ($f.Extension -eq '.otf') { 'OpenType' } else { 'TrueType' }
  $regName = if ($sty -and $sty -ne 'Regular' -and -not $fam.EndsWith($sty)) { "$fam $sty ($kind)" } else { "$fam ($kind)" }
  if ($Machine) {
    $dst = Join-Path 'C:\Windows\Fonts' $f.Name; Copy-Item $f.FullName $dst -Force
    Set-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts' -Name $regName -Value $f.Name
  } else {
    Copy-Item $f.FullName (Join-Path $adobe $f.Name) -Force
    $dst = Join-Path $userDir $f.Name; Copy-Item $f.FullName $dst -Force
    # 주의: New-Item -Force 는 기존 키를 지우고 새로 만든다(2026-11-23 사용자 글꼴 등록 454개 날림) — 없을 때만 만든다
    if (-not (Test-Path 'HKCU:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts')) { New-Item 'HKCU:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts' | Out-Null }
    Set-ItemProperty 'HKCU:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts' -Name $regName -Value $dst
  }
  [void][FontApi]::AddFontResourceW($dst); "설치 $($f.Name) → $regName"
}
$r = [IntPtr]::Zero; [void][FontApi]::SendMessageTimeoutW([IntPtr]0xffff, 0x001D, [IntPtr]::Zero, [IntPtr]::Zero, 2, 5000, [ref]$r)
"FONT_INSTALL_OK " + $(if ($Machine) { 'machine' } else { 'user' })
