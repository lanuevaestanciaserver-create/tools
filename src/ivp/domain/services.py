from src.ivp.domain.entities import RowEntity


def validate_row(row: RowEntity) -> RowEntity:
    print(f"is balance equals to {row.is_balanced}")
    if row.is_balanced:
        return row
    return row.set_has_error(True)


def auto_balance(row: RowEntity) -> RowEntity:
    new_row = validate_row(row)
    if new_row.has_error:
        new_row = new_row.set_sales_stock(
            new_row.initial_stock
            - new_row.change_stock
            - new_row.devolution_stock
            - new_row.loss_stock
            - new_row.end_stock
        )
        return new_row.set_has_error(False)
    return new_row
