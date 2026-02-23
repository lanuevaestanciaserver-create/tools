from src.ivp.domain.entities import RowEntity
from src.ivp.domain.services import auto_balance, validate_row


class TestServices:
    def test_validate_row_valid(self, product):
        fila = RowEntity(
            id=1,
            product=product,
            initial_stock=100.0,
            input_stock=50.0,
            sales_stock=30.0,
            change_stock=10.0,
            devolution_stock=0.0,
            loss_stock=10.0,
            end_stock=100.0,
        )

        result = validate_row(fila)
        assert result.has_error is False

    def test_validate_row_invalid(self, product):
        fila = RowEntity(
            id=1,
            product=product,
            initial_stock=100.0,
            input_stock=50.0,
            sales_stock=30.0,
            change_stock=10.0,
            devolution_stock=15.0,
            loss_stock=5.0,
            end_stock=150.0,
        )

        fila = validate_row(fila)
        assert fila.has_error

    def test_auto_balance_with_error(self, product):
        fila = RowEntity(
            id=1,
            product=product,
            initial_stock=100.0,
            input_stock=50.0,
            sales_stock=30.0,
            change_stock=10.0,
            devolution_stock=0.0,
            loss_stock=10.0,
            end_stock=0.0,
        )

        result = auto_balance(fila)
        assert result.has_error is False
        assert result.sales_stock == 80.0

    def test_auto_balance_without_error(self, product):
        fila = RowEntity(
            id=1,
            product=product,
            initial_stock=100.0,
            input_stock=50.0,
            sales_stock=30.0,
            change_stock=10.0,
            devolution_stock=0.0,
            loss_stock=10.0,
            end_stock=100.0,
        )

        result = auto_balance(fila)
        assert result.has_error is False
        assert result.sales_stock == 30.0
