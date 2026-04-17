def test_product_crud(client, auth_headers):
    create_payload = {
        "sku": "SKU-001",
        "name": "Laptop Empresarial",
        "description": "Equipo para oficina",
        "price": "19999.99",
        "currency": "MXN",
    }
    created = client.post("/api/v1/products", json=create_payload, headers=auth_headers)
    assert created.status_code == 201
    product_id = created.json()["id"]

    listed = client.get("/api/v1/products", headers=auth_headers)
    assert listed.status_code == 200
    assert len(listed.json()) == 1

    updated = client.put(
        f"/api/v1/products/{product_id}",
        json={"name": "Laptop Empresarial Pro", "price": "20999.99"},
        headers=auth_headers,
    )
    assert updated.status_code == 200
    assert updated.json()["name"] == "Laptop Empresarial Pro"

    deleted = client.delete(f"/api/v1/products/{product_id}", headers=auth_headers)
    assert deleted.status_code == 204
