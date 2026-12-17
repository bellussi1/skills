# Lab · A path and an exit code

Run in PowerShell on Windows with Python 3 available as python.exe. This probe constructs a string without creating a folder. It checks native argument passing, not filesystem permissions.

```powershell
$python = (Get-Command python.exe -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
$sample = Join-Path (Get-Location).Path 'sample [draft] files'
$arguments = @('-c', 'import sys; print(len(sys.argv)); print(sys.argv[1]); sys.exit(7)', $sample)
$output = & $python @arguments
$nativeCode = $LASTEXITCODE
if ($nativeCode -ne 7 -or $output[0] -ne '2' -or $output[1] -cne $sample) {
    throw 'Native argument or exit-code handling changed'
}
'Argument preserved and expected failure observed'
```

## Acceptance checks

The child receives one data argument and deliberately exits with 7. The probe succeeds only if both facts hold. In a production wrapper, propagate unexpected failure instead of treating 7 as success.

For a separate filesystem check, use an existing disposable folder containing brackets and compare Get-Item -LiteralPath with ordinary wildcard resolution. Avoid emitting real user paths into shared logs.
