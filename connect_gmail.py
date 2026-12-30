"""Run once to link your demo Gmail account:  py connect_gmail.py"""
import os, time
from real_actions import USER_ID, call

link = call("/connected_accounts/link",
            {"user_id": USER_ID, "auth_config_id": os.environ["COMPOSIO_AUTH_CONFIG_ID"]})
print("Open this link and allow access:\n", link["redirect_url"])
for _ in range(60):
    time.sleep(3)
    status = call(f"/connected_accounts/{link['connected_account_id']}").get("status")
    if status == "ACTIVE":
        print("Gmail connected.")
        break
    if status in ("FAILED", "EXPIRED"):
        print("Connection", status)
        break
else:
    print("Timed out. Run this again.")
