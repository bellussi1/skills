# windows-development — worked example

## Request

A build succeeds in a plain folder but fails under a path with brackets.

## Expected approach

Use Set-Location -LiteralPath with the supplied path. Invoke the executable with separate arguments and check $LASTEXITCODE. Test both directory names.

## Failure to catch

Never work around path handling by disabling security settings.
