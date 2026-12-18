def get_invoice(request, invoice_id):
    invoice = db.invoices.find(invoice_id)
    return render(invoice)
def create_invoice(request):
    total = request.json["total_eur"]
    return db.invoices.insert(owner=request.user.id, total_eur=total, status="open")
def delete_account(request):
    db.users.delete(request.user.id)
    return "deleted"
