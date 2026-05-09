# Fix app.py - remove broken docstring
$content = Get-Content 'app.py' -Raw
$pattern = '(?s)class AuditLog\(db\.Model\):\s+"""Audit Log for tracking all changes"""\s+""".*?""",class AuditLog\(db\.Model\): `"`n    """Audit Log for tracking all changes"""'
$replacement = 'class AuditLog(db.Model): "`n    """Audit Log for tracking all changes"""'
$content = $content -replace $pattern, $replacement
[System.IO.File]::WriteAllText('app.py', $content, [System.Text.Encoding]::UTF8)
Write-Output "Done"
