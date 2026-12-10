def validate_choice(prompt, allowed_options):
    """Validates user choice against a set of allowed options."""
    while True:
        choice = input(prompt).strip()
        if choice in allowed_options:
            return choice
        print(f"Invalid selection. Choose from: {sorted(list(allowed_options))}")


def validate_number(prompt, val_type=float, min_val=0):
    """Validates numeric inputs (int/float) with minimum bounds."""
    while True:
        try:
            val = val_type(input(prompt).strip())
            if val < min_val:
                print(f"Value must be at least {min_val}.")
                continue
            return val
        except ValueError:
            print(f"Invalid input. Please enter a valid {val_type.__name__}.")


def calculate_aggregates(data_dict, price_key="Price", qty_key="Stock"):
    """Calculates inventory totals and valuation metrics."""
    if not data_dict:
        return {
            "total_count": 0,
            "total_units": 0,
            "total_valuation": 0.0,
            "avg_price": 0.0,
        }

    total_count = len(data_dict)
    total_units = sum(v.get(qty_key, 0) for v in data_dict.values())
    total_val = sum(
        v.get(price_key, 0) * v.get(qty_key, 0) for v in data_dict.values()
    )
    avg_price = sum(v.get(price_key, 0) for v in data_dict.values()) / total_count

    return {
        "total_count": total_count,
        "total_units": total_units,
        "total_valuation": round(total_val, 2),
        "avg_price": round(avg_price, 2),
    }


def report(title, data_dict):
    """Outputs dataset items as clean, sequential sentences."""
    print(f"\n--- {title.upper()} ---")
    for pid, info in data_dict.items():
        size_info = (
            f" available in sizes {', '.join(info['Sizes'])}"
            if "Sizes" in info
            else ""
        )
        sentence = (
            f"Item {pid} is '{info['Name']}', categorized under {info['Category']}. "
            f"It is priced at ₹{info['Price']} with {info['Stock']} units remaining in stock{size_info}."
        )
        print(sentence)


def filter_dict_records(data_dict, criteria_key, match_value):
    """Filters nested dictionary records matching a criteria key-value pair."""
    return {
        k: v for k, v in data_dict.items() if v.get(criteria_key) == match_value
    }


def sort_nested_dict(data_dict, sort_key, reverse=True):
    """Sorts nested dictionary entries by an inner key."""
    return sorted(
        data_dict.items(),
        key=lambda item: item[1].get(sort_key, 0),
        reverse=reverse,
    )


def apply_factor_transformation(data_dict, field_name, factor):
    """Applies a multiplicative factor to update numeric fields across records."""
    for record in data_dict.values():
        if field_name in record and isinstance(record[field_name], (int, float)):
            record[field_name] = round(record[field_name] * factor, 2)