import json


def read_policy():
    """Reads the company travel policy."""

    with open("policy.md", "r", encoding="utf-8") as file:
        return file.read()


def check_receipts(claim):
    """Checks for missing receipts."""

    missing_receipts = []

    for expense in claim["expenses"]:

        if not expense.get("receipt_available", False):
            missing_receipts.append(expense["category"])

    return {
        "missing_receipts": missing_receipts,
        "all_receipts_available": len(missing_receipts) == 0
    }


def calculate_approved_amount(claim):

    approved_amount = 0
    deductions = []

    for expense in claim["expenses"]:

        category = expense["category"].lower()
        amount = expense["amount"]

        if category == "hotel":

            if amount > 8000:
                approved_amount += 8000

                deductions.append({
                    "category": "Hotel",
                    "claimed": amount,
                    "approved": 8000,
                    "reason": f"Exceeded hotel limit by ₹{amount-8000}"
                })

            else:
                approved_amount += amount

        elif category == "food":

            if amount > 3000:
                approved_amount += 3000

                deductions.append({
                    "category": "Food",
                    "claimed": amount,
                    "approved": 3000,
                    "reason": f"Exceeded food limit by ₹{amount-3000}"
                })

            else:
                approved_amount += amount

        else:
            approved_amount += amount

    return {
        "approved_amount": approved_amount,
        "deductions": deductions
    }