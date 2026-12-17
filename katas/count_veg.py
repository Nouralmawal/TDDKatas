
def count_veg(vegetables, veg_type):
    total = 0

    for veg in vegetables:
        if veg["type"] == veg_type:
            total += veg["quantity"]

    return total


def test_one_veg():
    vegetables = [
        {"name": "Parsnip", "type": "root", "quantity": 4}
    ]

    assert count_veg(vegetables, "root") == 4
    assert count_veg(vegetables, "leaf") == 0


def test_two_veg():
    vegetables = [
        {"name": "Parsnip", "type": "root", "quantity": 4},
        {"name": "Carrot", "type": "root", "quantity": 5}
    ]

    assert count_veg(vegetables, "root") == 9
    assert count_veg(vegetables, "leaf") == 0


def test_three_veg():
    vegetables = [
        {"name": "Parsnip", "type": "root", "quantity": 4},
        {"name": "Broccoli", "type": "brassica", "quantity": 1},
        {"name": "Carrot", "type": "root", "quantity": 5}
    ]

    assert count_veg(vegetables, "root") == 9
    assert count_veg(vegetables, "brassica") == 1
