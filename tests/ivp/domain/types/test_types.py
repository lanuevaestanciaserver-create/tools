import pytest
from src.ivp.domain.entities import ProductEntity, RowEntity
from src.ivp.domain.types.types import ImportType


# ─────────────────────────────────────────────
# ImportType — Estructura del Enum
# ─────────────────────────────────────────────


class TestImportTypeEnum:
    def test_enum_tiene_tipo_initial(self):
        assert hasattr(ImportType, "INITIAL")

    def test_enum_tiene_tipo_input(self):
        assert hasattr(ImportType, "INPUT")

    def test_enum_tiene_tipo_sales(self):
        assert hasattr(ImportType, "SALES")

    def test_enum_tiene_tipo_change(self):
        assert hasattr(ImportType, "CHANGE")

    def test_enum_tiene_tipo_devolution(self):
        assert hasattr(ImportType, "DEVOLUTION")

    def test_enum_tiene_tipo_loss(self):
        assert hasattr(ImportType, "LOSS")

    def test_enum_tiene_tipo_end(self):
        assert hasattr(ImportType, "END")

    def test_enum_tiene_exactamente_siete_tipos(self):
        assert len(ImportType) == 7


# ─────────────────────────────────────────────
# calculate_import — Cálculos por tipo
# ─────────────────────────────────────────────


class TestCalculateImport:
    def test_calculate_import_initial(self, valid_row):
        """initial_stock(100) * price(100) = 10_000"""
        resultado = valid_row.calculate_import(ImportType.INITIAL)
        assert resultado == pytest.approx(10_000.0)

    def test_calculate_import_input(self, valid_row):
        """input_stock(50) * price(100) = 5_000"""
        resultado = valid_row.calculate_import(ImportType.INPUT)
        assert resultado == pytest.approx(5_000.0)

    def test_calculate_import_sales(self, valid_row):
        """sales_stock(30) * price(100) = 3_000"""
        resultado = valid_row.calculate_import(ImportType.SALES)
        assert resultado == pytest.approx(3_000.0)

    def test_calculate_import_change(self, valid_row):
        """change_stock(10) * price(100) = 1_000"""
        resultado = valid_row.calculate_import(ImportType.CHANGE)
        assert resultado == pytest.approx(1_000.0)

    def test_calculate_import_devolution(self, valid_row):
        """devolution_stock(15) * price(100) = 1_500"""
        resultado = valid_row.calculate_import(ImportType.DEVOLUTION)
        assert resultado == pytest.approx(1_500.0)

    def test_calculate_import_loss(self, valid_row):
        """loss_stock(5) * price(100) = 500"""
        resultado = valid_row.calculate_import(ImportType.LOSS)
        assert resultado == pytest.approx(500.0)

    def test_calculate_import_end(self, valid_row):
        """end_stock(105) * price(100) = 10_500"""
        resultado = valid_row.calculate_import(ImportType.END)
        assert resultado == pytest.approx(10_500.0)


# ─────────────────────────────────────────────
# calculate_import — Precio decimal
# ─────────────────────────────────────────────


class TestCalculateImportPrecioDecimal:
    @pytest.fixture
    def row_precio_decimal(self):
        """
        Fila con precio decimal:
        40 + 10 - 20 - 5 - 5 = 20
        """
        producto = ProductEntity(id=3, name="Azucar", price=2.75, um="KG")
        return RowEntity(
            id=5,
            product=producto,
            initial_stock=40.0,
            input_stock=10.0,
            sales_stock=20.0,
            change_stock=5.0,
            devolution_stock=0.0,
            loss_stock=5.0,
            end_stock=20.0,
        )

    def test_calculate_import_initial_precio_decimal(self, row_precio_decimal):
        """initial_stock(40) * price(2.75) = 110.0"""
        assert row_precio_decimal.calculate_import(ImportType.INITIAL) == pytest.approx(
            110.0
        )

    def test_calculate_import_input_precio_decimal(self, row_precio_decimal):
        """input_stock(10) * price(2.75) = 27.5"""
        assert row_precio_decimal.calculate_import(ImportType.INPUT) == pytest.approx(
            27.5
        )

    def test_calculate_import_sales_precio_decimal(self, row_precio_decimal):
        """sales_stock(20) * price(2.75) = 55.0"""
        assert row_precio_decimal.calculate_import(ImportType.SALES) == pytest.approx(
            55.0
        )

    def test_calculate_import_change_precio_decimal(self, row_precio_decimal):
        """change_stock(5) * price(2.75) = 13.75"""
        assert row_precio_decimal.calculate_import(ImportType.CHANGE) == pytest.approx(
            13.75
        )

    def test_calculate_import_loss_precio_decimal(self, row_precio_decimal):
        """loss_stock(5) * price(2.75) = 13.75"""
        assert row_precio_decimal.calculate_import(ImportType.LOSS) == pytest.approx(
            13.75
        )

    def test_calculate_import_end_precio_decimal(self, row_precio_decimal):
        """end_stock(20) * price(2.75) = 55.0"""
        assert row_precio_decimal.calculate_import(ImportType.END) == pytest.approx(
            55.0
        )


# ─────────────────────────────────────────────
# calculate_import — Caso borde: precio cero
# ─────────────────────────────────────────────


class TestCalculateImportPrecioCero:
    @pytest.fixture
    def row_precio_cero(self):
        """Fila con producto de precio 0."""
        producto = ProductEntity(id=4, name="Muestra Gratis", price=0.0, um="U")
        return RowEntity(
            id=6,
            product=producto,
            initial_stock=100.0,
            input_stock=50.0,
            sales_stock=30.0,
            change_stock=10.0,
            devolution_stock=5.0,
            loss_stock=5.0,
            end_stock=105.0,
        )

    def test_todos_los_imports_son_cero_cuando_precio_es_cero(self, row_precio_cero):
        """Con precio 0, el importe de cualquier tipo debe ser 0."""
        for tipo in ImportType:
            resultado = row_precio_cero.calculate_import(tipo)
            assert resultado == pytest.approx(0.0), (
                f"Falló para ImportType.{tipo.name}: esperado 0.0, obtenido {resultado}"
            )


# ─────────────────────────────────────────────
# calculate_import — Caso borde: stocks en cero
# ─────────────────────────────────────────────


class TestCalculateImportStocksEnCero:
    def test_todos_los_imports_son_cero_cuando_stocks_son_cero(self, zero_row):
        """Con todos los stocks en 0, el importe de cualquier tipo debe ser 0."""
        for tipo in ImportType:
            resultado = zero_row.calculate_import(tipo)
            assert resultado == pytest.approx(0.0), (
                f"Falló para ImportType.{tipo.name}: esperado 0.0, obtenido {resultado}"
            )
