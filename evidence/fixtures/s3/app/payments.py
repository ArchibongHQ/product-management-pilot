def webhook(request):
    event = request.json
    if event["type"] == "payment.succeeded":
        db.invoices.mark_paid(event["invoice_id"])
    return "ok"
