# Run from a Windows PowerShell session with Node 22.16+ and Git in PATH.
# The repository and learner's work/ are read-only inputs to this rehearsal.
$ErrorActionPreference = 'Stop'
# A deliberate red test or no-index diff returns 1, handled explicitly below.
$PSNativeCommandUseErrorActionPreference = $false
$lab = Join-Path ([IO.Path]::GetTempPath()) ('handbook-cart-' + [Guid]::NewGuid())
New-Item -ItemType Directory -Path $lab | Out-Null
Write-Output "Evidence: $lab"
Push-Location $lab
try {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'starter') -Destination starter -Recurse
    Copy-Item -LiteralPath starter -Destination work -Recurse
    $old = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256

    function Check-Test($target, $log, $code, $passed, $failed) {
        & node --test --test-reporter=tap $target > $log
        $result = $LASTEXITCODE
        $lines = Get-Content $log -Raw
        if ($result -ne $code -or $lines -notmatch "(?m)^# pass ${passed}\s*$" -or $lines -notmatch "(?m)^# fail ${failed}\s*$") {
            throw "Unexpected result for ${target}: exit=$result. See $log"
        }
        if ($failed -eq 1 -and $lines -notmatch '-360 !== 36') { throw "Missing discount mismatch in $log" }
        Write-Output "${log}: pass=$passed fail=$failed exit=$result"
    }
    Check-Test 'work/cart.test.js' 'red.txt' 1 2 1
    # Reference rehearsal only: replace the buggy expression in the COPY.
    $impl = (Resolve-Path 'work/cart.js').Path
    $text = [IO.File]::ReadAllText($impl)
    if ([regex]::Matches($text, 'subtotal \* discountPercent;').Count -ne 1) { throw 'Expected a single discount expression' }
    [IO.File]::WriteAllText($impl, $text.Replace('subtotal * discountPercent;', 'subtotal * (discountPercent / 100);'), [Text.UTF8Encoding]::new($false))
    Check-Test 'work/cart.test.js' 'green.txt' 0 3 0
    & git --no-pager diff --no-index -- starter/cart.js work/cart.js > implementation.diff
    if ($LASTEXITCODE -ne 1) { throw 'Expected an implementation diff' }
    & git --no-pager diff --no-index -- starter/cart.test.js work/cart.test.js > tests.diff
    if ($LASTEXITCODE -ne 0) { throw 'Tests differ' }
    $expected = (Get-FileHash (Join-Path $PSScriptRoot 'solution/cart.js')).Hash
    if ((Get-FileHash $impl).Hash -ne $expected) { throw 'Implementation differs from the reference bytes' }
    if ((Get-FileHash work/cart.test.js).Hash -ne $old[1].Hash) { throw 'Test bytes differ' }
    Check-Test 'starter/cart.test.js' 'original.txt' 1 2 1
    $after = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
    if (Compare-Object $old.Hash $after.Hash -SyncWindow 0) { throw 'Original changed' }
    Write-Output 'implementation diff=1; test diff=0; original unchanged'
} finally {
    Pop-Location
}
# The final native command deliberately saw the untouched failing starter.
# Report the outcome of this verification script, not that expected child status.
exit 0
