from bot.client import client

try:
    account_info = client.futures_account()

    print("✅ Connected to Binance Futures Testnet!")
    print("Account connection successful.")

except Exception as e:
    print("❌ Connection failed!")
    print(e)