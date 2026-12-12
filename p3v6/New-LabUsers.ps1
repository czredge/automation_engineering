<#
.SYNOPSIS
  Creates directory accounts for new hires from a CSV, adds their groups, and reports the result.
.EXAMPLE
  ./New-LabUsers.ps1 -CsvPath ./new-hires.csv
#>
param(
    [Parameter(Mandatory)] [string] $CsvPath,
    [string] $DirectoryUrl = 'http://localhost:8100'
)

$roles   = Import-PowerShellDataFile ./roles.psd1
$headers = @{ Authorization = "Bearer $env:DIRECTORY_TOKEN" }   # where the token should live: a later lesson

function ConvertTo-Username([string] $First, [string] $Last) {
    # José Núñez -> jose.nunez ; Mary-Kate O'Brien -> mary-kate.obrien
    $plain = "$First.$Last".Normalize([Text.NormalizationForm]::FormD) -replace '\p{Mn}', ''
    ($plain.ToLower() -replace "[^a-z0-9.\-]", '')
}

$results = Import-Csv $CsvPath | ForEach-Object {
    $row = $_                                  # inside catch, $_ is the error, not the row
    $username = ConvertTo-Username $row.first_name $row.last_name
    $body = @{
        username     = $username
        display_name = "$($row.first_name) $($row.last_name)"
        department   = $row.department
        email        = "$username@larkfield.example"
    }
    try {
        $null = Invoke-RestMethod -Method Post -Uri "$DirectoryUrl/users" -Headers $headers -Body ($body | ConvertTo-Json) -ContentType 'application/json'
        $groups = @('all-staff') + $roles[$row.department]
        foreach ($g in $groups) {
            $null = Invoke-RestMethod -Method Put -Uri "$DirectoryUrl/users/$username/groups/$g" -Headers $headers
        }
        [pscustomobject]@{ Username = $username; Department = $row.department; Status = 'created'; Groups = $groups -join ','; Error = '' }
    }
    catch {
        $code = [int]$_.Exception.Response.StatusCode
        $msg  = try { ($_.ErrorDetails.Message | ConvertFrom-Json).detail } catch { $_.Exception.Message }
        [pscustomobject]@{ Username = $username; Department = $row.department; Status = 'failed'; Groups = ''; Error = "$code $msg" }
    }
}

# Out-String -Width: with no console (a scheduled job, a log), a table needs an explicit width
$results | Format-Table -AutoSize | Out-String -Width 160
$results | Export-Csv ./new-hires-result.csv -NoTypeInformation
$results | Group-Object Status -NoElement | Format-Table Name, Count | Out-String -Width 160
