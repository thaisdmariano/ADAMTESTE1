$url = 'https://aka.ms/vs/17/release/vc_redist.x64.exe'
$out = Join-Path $env:TEMP 'vc_redist.x64.exe'
Invoke-WebRequest -Uri $url -OutFile $out
Start-Process -FilePath $out -ArgumentList '/install','/quiet','/norestart' -Wait
