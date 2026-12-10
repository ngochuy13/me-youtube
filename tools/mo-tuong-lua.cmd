@echo off
rem Mo cong 8765 cho mang noi bo (de iPhone xem trang theo doi agent). Bam dup -> UAC -> Yes.
net session >nul 2>&1
if %errorlevel% neq 0 (
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
powershell -NoProfile -Command "if (Get-NetFirewallRule -DisplayName 'AI Dung Ngay - trang theo doi (LAN)' -ErrorAction SilentlyContinue) { 'Luat da co san.' } else { New-NetFirewallRule -DisplayName 'AI Dung Ngay - trang theo doi (LAN)' -Direction Inbound -Protocol TCP -LocalPort 8765 -RemoteAddress LocalSubnet -Action Allow -Profile Any | Out-Null; 'Da tao luat tuong lua cho cong 8765 (LAN).' }"
pause
