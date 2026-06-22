import time
import random
import requests

# Paste your Discord Channel Webhook URL inside the quotation marks below
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1518553498353139733/bBrwSVzAlgHSIg57ZZestoXw4LHT-D5nPC3ofXr371HIqzCaz7OBno6z6kF1eoAhUXLx"

# Targeted 2012-2015 era range
START_ID = 1500000
END_ID = 3100000

def send_to_discord(group_id, group_name):
    """Sends an instant clickable notification to your Discord channel."""
    payload = {
        "content": f"🚨 **FREE ROBLOX GROUP FOUND!** 🚨\n"
                   f"**Name:** {group_name}\n"
                   f"**Link:** https://roblox.com{group_id}\n"
                   f"👉 *Open this link on your iPad/PC and click Join immediately!*"
    }
    try:
        requests.post(DISCORD_WEBHOOK_URL, json=payload)
    except Exception as e:
        print(f"Failed to send Discord notification: {e}")

def check_groups():
    print("Background scanner active. Monitoring Roblox API...")
    
    while True:
        group_id = random.randint(START_ID, END_ID)
        url = f"https://roblox.com{group_id}"
        
        try:
            response = requests.get(url)
            
            # Anti-Ban Protection: If Roblox rate-limits you, pause automatically
            if response.status_code == 429:
                print("Rate limited! Pausing for 30 seconds...")
                time.sleep(30)
                continue
                
            if response.status_code == 200:
                data = response.json()
                
                # Check 1: Owner must be completely missing (None)
                # Check 2: Public entry must be True (Bypasses all closed/manual approval groups)
                if data.get("owner") is None and data.get("publicEntryAllowed") is True:
                    group_name = data.get('name', 'Unknown')
                    print(f"\n[SUCCESS] Found Open Group: {group_name} (ID: {group_id})")
                    
                    # Alert your devices via Discord
                    send_to_discord(group_id, group_name)
                    
        except Exception as e:
            pass # Ignore occasional network drops to keep running smoothly
            
        # 2.5 second cooldown keeps your home network completely safe from IP bans
        time.sleep(2.5)

if __name__ == "__main__":
    check_groups()
