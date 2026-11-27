param([ValidateSet('tex','bib','full')][string]$Stage='tex',[ValidateRange(1,30000)][int]$MutexTimeoutMs=5000)
$ErrorActionPreference='Stop'
$slot=[Threading.Mutex]::new($false,'Global\InterlanguageTeXSlotV1')
$acquired=$false;$abandoned=$false;$worker=$null;$exitCode=$null
$started=[DateTime]::UtcNow.ToString('o')
$passes=[Collections.Generic.List[object]]::new()
$outDir=Join-Path $PSScriptRoot 'build'
if(!(Test-Path -LiteralPath $outDir)){New-Item -ItemType Directory -Path $outDir|Out-Null}
try {
  try{$acquired=$slot.WaitOne($MutexTimeoutMs)}catch [Threading.AbandonedMutexException] {$acquired=$true;$abandoned=$true}
  if(!$acquired){throw 'TeX slot busy; no worker launched'}
  $sequence=if($Stage-eq'full'){@('tex','bib','tex','tex')}else{@($Stage)}
  $pass=0
  foreach($currentStage in $sequence){
  $pass++
  if($currentStage-eq'bib' -and !(Select-String -LiteralPath (Join-Path $outDir 'reader.aux') -SimpleMatch '\citation{' -Quiet)){
    $passes.Add(@{pass=$pass;stage='bib';status='skipped_no_citation_commands_in_current_aux';pid=$null;exit_code=0})
    continue
  }
  $exe=(Get-Command $(if($currentStage-eq'tex'){'xelatex'}else{'bibtex'}) -ErrorAction Stop).Source
  $psi=[Diagnostics.ProcessStartInfo]::new()
  $psi.FileName=$exe;$psi.WorkingDirectory=$PSScriptRoot
  $psi.UseShellExecute=$false;$psi.CreateNoWindow=$true
  $psi.RedirectStandardOutput=$true;$psi.RedirectStandardError=$true
  if($currentStage-eq'tex'){
    foreach($arg in @('-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-output-directory=build','reader.tex')){$psi.ArgumentList.Add($arg)}
  }else{$psi.ArgumentList.Add('build/reader')}
  $worker=[Diagnostics.Process]::new();$worker.StartInfo=$psi
  [void]$worker.Start()
  $stdout=$worker.StandardOutput.ReadToEndAsync();$stderr=$worker.StandardError.ReadToEndAsync()
  if(!$worker.WaitForExit(60000)){$worker.Kill($true);$worker.WaitForExit();throw 'Captured TeX tree exceeded 60 seconds and was stopped'}
  $exitCode=$worker.ExitCode
  $text=$stdout.GetAwaiter().GetResult()+$stderr.GetAwaiter().GetResult()
  [IO.File]::WriteAllText((Join-Path $outDir ($currentStage+'-console.txt')),$text,[Text.UTF8Encoding]::new($false))
  # Immediate log inspection remains inside the same mutex lifetime.
  $tail=($text -split '\r?\n'|Select-Object -Last 22)-join [Environment]::NewLine
  Write-Output $tail
  $passes.Add(@{pass=$pass;stage=$currentStage;pid=$worker.Id;exit_code=$exitCode;ended_utc=[DateTime]::UtcNow.ToString('o');console_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $outDir ($currentStage+'-console.txt'))).Hash})
  if($exitCode-ne0){throw "Build pass $pass ($currentStage) failed with exit code $exitCode"}
  $worker.Dispose();$worker=$null
  }
} finally {
  if($worker -and !$worker.HasExited){$worker.Kill($true);$worker.WaitForExit()}
  $receipt=@{started_utc=$started;ended_utc=[DateTime]::UtcNow.ToString('o');stage=$Stage;mutex='Global\InterlanguageTeXSlotV1';acquired=$acquired;abandoned_recovered=$abandoned;exit_code=$exitCode;passes=@($passes.ToArray());pid=if($worker){$worker.Id}else{$null}}
  [IO.File]::WriteAllText((Join-Path $outDir ('run-'+[DateTime]::UtcNow.ToString('yyyyMMddTHHmmssfff')+'.json')),($receipt|ConvertTo-Json -Depth 5),[Text.UTF8Encoding]::new($false))
  if($acquired){$slot.ReleaseMutex()};$slot.Dispose()
  if($worker){$worker.Dispose()}
}
if($exitCode-ne0){exit 1}
