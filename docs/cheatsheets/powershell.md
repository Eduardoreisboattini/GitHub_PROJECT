# PowerShell rápido

```powershell
Get-Content log.txt | Where-Object { $_ -match 'FAILED' } | Group-Object
```
