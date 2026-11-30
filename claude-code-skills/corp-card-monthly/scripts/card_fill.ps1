# 법인카드 월 정리 — 작업 사본 xlsx 에 행 추가 + 영수증 시트에 그림/번호 붙이기 (Excel COM, 그림 보존)
# 사고 배경(2026-11-25): openpyxl 저장은 영수증 그림을 날린다 → COM 만 쓴다.
#   번호를 그림 '바로 윗줄'에 넣었더니 Excel 저장 앵커가 COM Top 계산보다 두 줄 위라 그림이 번호를 덮음("번호 없잖아")
#   → 그림은 TopLeftCell.Row 가 (번호줄+2) 이상이 될 때까지 내리고, 번호는 그림의 TopLeftCell 열에 넣는다.
# 사용: powershell -File card_fill.ps1 -Work <사본.xlsx> -RowsJson <rows.json> -ImgDir <그림폴더>
param([Parameter(Mandatory)]$Work,[Parameter(Mandatory)]$RowsJson,[Parameter(Mandatory)]$ImgDir,
      $Owner='박성환',$Card='5531-8440-0984-4034',$CardCo='하나',$Company='맥앤윕')
$ErrorActionPreference='Stop'
$rows=Get-Content $RowsJson -Raw -Encoding UTF8 | ConvertFrom-Json
function Set-C($sh,$a,$v){ if($v -ne $null -and "$v" -ne ''){ if($v -is [double] -or $v -is [int] -or $v -is [long]){ $sh.Range($a).Formula=[string]$v } else { $sh.Range($a).Value2=[string]$v } } }
$xl=New-Object -ComObject Excel.Application; $xl.Visible=$false; $xl.DisplayAlerts=$false; $xl.AskToUpdateLinks=$false
$wb=$null
try {
 $wb=$xl.Workbooks.Open((Resolve-Path $Work).Path,0,$false)
 $ws=$wb.Worksheets.Item('01')
 $r=4; while($ws.Range("B$r").Text -ne ''){ $r++ }          # 회사명(B) 빈 첫 줄 = 템플릿 줄(순번·월만 있음)
 $month=$ws.Range("D$r").Value2
 $labels=@()
 foreach($x in $rows){
  Set-C $ws "B$r" $Company; Set-C $ws "C$r" $x.kind; if($month){}else{ Set-C $ws "D$r" ([int]$x.month) }; Set-C $ws "E$r" ([int]$x.day)
  Set-C $ws "F$r" $CardCo; Set-C $ws "G$r" $Card; Set-C $ws "H$r" ([long]$x.amount)
  if($ws.Range("J$r").Formula -eq ''){ $ws.Range("J$r").Formula="=SUM(H${r}:I${r})" }
  Set-C $ws "K$r" $x.merchant; Set-C $ws "L$r" $x.seller; Set-C $ws "M$r" $x.bizno; Set-C $ws "N$r" $x.tax
  Set-C $ws "O$r" $x.content; Set-C $ws "P$r" $x.project; Set-C $ws "Q$r" $Owner; Set-C $ws "R$r" '영수증 첨부'
  $labels+=,@([string]$ws.Range("A$r").Text, $x.image); $r++
 }
 $rs=$wb.Worksheets.Item('영수증')
 # 높이 기준 = 기존 그림 높이 중앙값 ("사이즈도 영수증 너무커 다른거 만하게")
 $hs=@(); foreach($s in $rs.Shapes){ $hs+=[double]$s.Height }; $hs=$hs|Sort-Object; $H=$hs[[int]($hs.Count/2)]
 $bottom=0; foreach($s in $rs.Shapes){ if($s.BottomRightCell.Row -gt $bottom){$bottom=$s.BottomRightCell.Row} }
 $ur=$rs.UsedRange; $ub=$ur.Row+$ur.Rows.Count-1; if($ub -gt $bottom){$bottom=$ub}
 $lr=$bottom+3; $col=1
 foreach($l in $labels){
  $p=$rs.Shapes.AddPicture((Join-Path $ImgDir $l[1]),0,-1,[double]$rs.Cells.Item($lr,$col).Left,[double]$rs.Cells.Item($lr+2,1).Top,-1,-1)
  $p.LockAspectRatio=-1; $p.Height=$H
  $k=0; while($p.TopLeftCell.Row -lt ($lr+2) -and $k -lt 300){ $p.Top=$p.Top+3; $k++ }
  $c=$rs.Cells.Item($lr,$p.TopLeftCell.Column)
  $c.Formula=$l[0]; $c.Font.Bold=$true; $c.Font.Color=255; $c.Font.Size=14; $c.HorizontalAlignment=1
  "LABEL $($l[0]) -> $($c.Address(0,0)) img=$($l[1])"
  $right=$p.Left+$p.Width+10; while($rs.Cells.Item($lr,$col).Left -lt $right){ $col++ }
 }
 $wb.Save()
 "FILL_OK rows=$($rows.Count) lastRow=$($r-1) labelRow=$lr"
} finally { if($wb){$wb.Close($false)}; $xl.Quit(); [Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null }
