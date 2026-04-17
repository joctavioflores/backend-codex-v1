def test_quote_crud_and_pdf(client, auth_headers):
    product = client.post(
        "/api/v1/products",
        json={
            "sku": "SKU-QUOTE",
            "name": "Monitor 27",
            "description": "Monitor corporativo",
            "price": "4500.00",
            "currency": "MXN",
        },
        headers=auth_headers,
    )
    product_id = product.json()["id"]

    create_quote = client.post(
        "/api/v1/quotes",
        json={
            "customer_name": "Cliente Demo",
            "customer_email": "cliente@example.com",
            "notes": "Entrega en 5 dias",
            "status": "draft",
            "items": [{"product_id": product_id, "quantity": 2}],
        },
        headers=auth_headers,
    )
    assert create_quote.status_code == 201
    quote_id = create_quote.json()["id"]
    assert create_quote.json()["total"] == "9000.00"

    updated = client.put(
        f"/api/v1/quotes/{quote_id}",
        json={
            "customer_name": "Cliente Demo 2",
            "customer_email": "cliente2@example.com",
            "notes": "Actualizar cantidades",
            "status": "sent",
            "items": [{"product_id": product_id, "quantity": 3}],
        },
        headers=auth_headers,
    )
    assert updated.status_code == 200
    assert updated.json()["total"] == "13500.00"

    pdf_response = client.get(f"/api/v1/quotes/{quote_id}/pdf", headers=auth_headers)
    assert pdf_response.status_code == 200
    assert pdf_response.headers["content-type"] == "application/pdf"

    deleted = client.delete(f"/api/v1/quotes/{quote_id}", headers=auth_headers)
    assert deleted.status_code == 204
