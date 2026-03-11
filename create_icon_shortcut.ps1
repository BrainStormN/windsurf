
$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("C:\Users\brian\Desktop\0CORE Desktop App.lnk")
$Shortcut.TargetPath = "f:\2026 BUSINESS IDEAS\00 CORE\CascadeProjects\windsurf-product\ECOSYSTEM_MONETIZATION_ENGINE\0CORE_Launcher.bat"
$Shortcut.WorkingDirectory = "f:\2026 BUSINESS IDEAS\00 CORE\CascadeProjects\windsurf-product\ECOSYSTEM_MONETIZATION_ENGINE"
$Shortcut.IconLocation = "f:\2026 BUSINESS IDEAS\00 CORE\CascadeProjects\windsurf-product\ECOSYSTEM_MONETIZATION_ENGINE\icons\0CORE_icon.ico"
$Shortcut.Description = "0CORE Professional Desktop Application"
$Shortcut.WindowStyle = 1
$Shortcut.Save()
