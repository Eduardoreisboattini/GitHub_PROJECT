# Dia 004 - Programming Progress Tracker
# As formigas tentaram entrar em casa. Em PowerShell, conto as tentativas
# barradas por entrada e disparo alerta onde o exercito insiste.
# E o mesmo problema dos Dias 001 a 003 (contar e alertar), agora no Windows.

$tentativas = @(
    [PSCustomObject]@{ Entrada = "porta da cozinha"; Resultado = "Barrada" }
    [PSCustomObject]@{ Entrada = "janela da sala";    Resultado = "Barrada" }
    [PSCustomObject]@{ Entrada = "porta da cozinha"; Resultado = "Barrada" }
    [PSCustomObject]@{ Entrada = "porta da cozinha"; Resultado = "Barrada" }
    [PSCustomObject]@{ Entrada = "janela da sala";    Resultado = "Barrada" }
    [PSCustomObject]@{ Entrada = "porta da cozinha"; Resultado = "Barrada" }
    [PSCustomObject]@{ Entrada = "janela da sala";    Resultado = "Entrou" }
)

$limiteAlerta = 3

Write-Host "Tentativas barradas por entrada:"

$barradas = $tentativas |
    Where-Object { $_.Resultado -eq "Barrada" } |
    Group-Object Entrada |
    Sort-Object Count -Descending

foreach ($grupo in $barradas) {
    Write-Host ("{0}: {1}" -f $grupo.Name, $grupo.Count)

    if ($grupo.Count -ge $limiteAlerta) {
        Write-Host ("ALERTA: rota principal do exercito de formigas: {0}" -f $grupo.Name)
    }
}
