<#
.SYNOPSIS
  Makes the directory match the new-hire CSV. Safe to run again: it creates what's missing,
  adds missing groups, and leaves the rest alone. Retries temporary errors with backoff.
#>
param(
    [Parameter(Mandatory)] [string] $CsvPath,
    [string] $DirectoryUrl = 'http://localhost:8100',
    [int] $MaxAttempts = 4
)

$roles   = Import-PowerShellDataFile ./roles.psd1
# the token: read from a file the service decrypts for this run only (never from the command line or a setting)
$tokenFile = $env:DIRECTORY_TOKEN_FILE
if (-not $tokenFile -or -not (Test-Path $tokenFile)) { Write-Error 'no directory token file: set DIRECTORY_TOKEN_FILE'; exit 2 }
$token = (Get-Content -Raw $tokenFile).Trim()
$headers = @{ Authorization = "Bearer $token"
              'X-On-Behalf-Of' = "hr:$(Split-Path -Leaf $CsvPath)"            # the HR file is the source of every change
              'X-Request-Id'   = "onboarding:$env:INVOCATION_ID"              # this run; the same id is in its journal
              'X-Reason'       = 'new hire' }

function Invoke-Directory {
    # Calls the directory API; retries only errors that can go away on their own (429, 5xx, no answer).
    param([string] $Method, [string] $Path, $Body)
    for ($attempt = 1; ; $attempt++) {
        try {
            $call = @{ Method = $Method; Uri = "$DirectoryUrl$Path"; Headers = $headers; TimeoutSec = 10 }
            if ($Body) { $call.Body = ($Body | ConvertTo-Json); $call.ContentType = 'application/json' }
            return Invoke-RestMethod @call
        }
        catch {
            $code = [int]$_.Exception.Response.StatusCode
            $temporary = $code -eq 0 -or $code -eq 429 -or $code -ge 500
            if (-not $temporary -or $attempt -ge $MaxAttempts) { throw }
            $wait = [math]::Pow(2, $attempt) + (Get-Random -Maximum 1.0)     # 2, 4, 8 s, plus jitter
            Write-Warning ("{0} {1} -> {2}; attempt {3} of {4}, retrying in {5:N1}s" -f $Method, $Path, $code, $attempt, $MaxAttempts, $wait)
            Start-Sleep -Seconds $wait
        }
    }
}

function ConvertTo-Username([string] $First, [string] $Last) {
    $plain = "$First.$Last".Normalize([Text.NormalizationForm]::FormD) -replace '\p{Mn}', ''
    ($plain.ToLower() -replace "[^a-z0-9.\-]", '')
}

$results = Import-Csv $CsvPath | ForEach-Object {
    $row = $_
    $username = ConvertTo-Username $row.first_name $row.last_name
    try {
        # 0. check the input before touching anything: an unknown department would create a half-finished account
        if (-not $roles.ContainsKey($row.department)) { throw "unknown department '$($row.department)': add it to roles.psd1 or fix the CSV" }
        $want = @('all-staff') + $roles[$row.department]
        # 1. look before you act: does the account exist?
        $user = try { Invoke-Directory GET "/users/$username" } catch { if ([int]$_.Exception.Response.StatusCode -eq 404) { $null } else { throw } }
        $status = 'unchanged'
        if (-not $user) {
            $user = Invoke-Directory POST '/users' @{ username = $username; display_name = "$($row.first_name) $($row.last_name)"
                                                    department = $row.department; email = "$username@larkfield.example" }
            $status = 'created'
        }
        # 2. add only the groups that are missing (adding a group is safe to repeat anyway)
        $missing = $want | Where-Object { $_ -notin $user.groups }
        foreach ($g in $missing) { $null = Invoke-Directory PUT "/users/$username/groups/$g" }
        if ($missing -and $status -eq 'unchanged') { $status = 'fixed' }
        [pscustomobject]@{ Username = $username; Status = $status; Added = ($missing -join ','); Error = '' }
    }
    catch {
        $msg = if ($_.Exception.Response) { "$([int]$_.Exception.Response.StatusCode) $($_.ErrorDetails.Message)" } else { $_.Exception.Message }
        [pscustomobject]@{ Username = $username; Status = 'failed'; Added = ''; Error = $msg }
    }
}

$results | Format-Table -AutoSize | Out-String -Width 160
if ($results.Status -contains 'failed') { exit 1 }     # a scheduler sees the failure; rerunning finishes the job
