import requests
import json

class ZarinpalPayment:
    def __init__(self, merchant_id, callback_url):
        self.api_url = "https://payment.zarinpal.com/pg/v4/payment/request.json"
        self.verify_url = "https://payment.zarinpal.com/pg/v4/payment/verify.json"
        self.merchant_id = merchant_id
        self.callback_url = callback_url

    def create_payment(self, amount, description, mobile=None, email=None, order_id=None, currency="IRT"):
        payload = {
            "merchant_id": self.merchant_id,
            "amount": amount,
            "callback_url": self.callback_url,
            "description": description,
            "metadata": {k: v for k, v in [("mobile", mobile), ("email", email), ("order_id", order_id)] if v},
            "currency": currency
        }

        response = requests.post(self.api_url, json=payload)
        data = response.json().get("data", {})
        if response.status_code == 200 and data.get("code") == 100:
            return data
        print("❌ Error:", response.json().get("errors"))
        return None

    def verify_payment(self, amount, authority):
        payload = {
            "merchant_id": self.merchant_id,
            "amount": amount,
            "authority": authority
        }

        response = requests.post(self.verify_url, json=payload)
        data = response.json().get("data", {})
        if response.status_code == 200 and data.get("code") in [100, 101]:
            return {**data, "success": True}
        return {"success": False, "message": data.get("message", "تراکنش ناموفق بود.")}


# Replace with your actual merchant ID and callback URL
zarinpal = ZarinpalPayment(merchant_id="xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx", callback_url="https://yourdomain.ir/verify")

# Step 1: Create a payment
payment = zarinpal.create_payment(
    amount=1000,
    description="خرید محصول آموزشی",
    mobile="09123456789",
    email="user@example.com"
)

if payment:
    print("✅ Payment link:", f"https://www.zarinpal.com/pg/StartPay/{payment['authority']}")

# Step 2: After redirect, verify payment (usually done in your callback view)
# authority = request.GET.get("Authority")
# verified = zarinpal.verify_payment(amount=1000, authority=authority)
# print(verified)
