# PowerShell script to test the webhook
$headers = @{
    "Content-Type" = "application/json"
}

$body = @{
    signal = "buy"
    symbol = "BTCUSDT"
    price = 92000
    timestamp = (Get-Date).ToString("yyyy-MM-ddTHH:mm:ss")
    rsi = 25.5
} | ConvertTo-Json

Write-Host "Testing webhook server..."

try {
    # Test health endpoint
    $healthResponse = Invoke-RestMethod -Uri "http://localhost:5000/" -Method GET
    Write-Host "✓ Server is running: $($healthResponse.status)"
    
    # Test webhook endpoint
    Write-Host "Sending test signal..."
    $webhookResponse = Invoke-RestMethod -Uri "http://localhost:5000/webhook" -Method POST -Headers $headers -Body $body
    Write-Host "✓ Webhook response: $($webhookResponse.status)"
    
    # Check status
    $statusResponse = Invoke-RestMethod -Uri "http://localhost:5000/status" -Method GET
    Write-Host "✓ Exchange connected: $($statusResponse.exchange.connected)"
    Write-Host "✓ USDT Balance: $($statusResponse.balances.USDT)"
    
} catch {
    Write-Host "✗ Error: $($_.Exception.Message)"
}