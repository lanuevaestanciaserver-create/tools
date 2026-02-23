import pytest

from src.ivp.domain.entities import ProductEntity, RowEntity

# ─────────────────────────────────────────────
# ProductEntity
# ─────────────────────────────────────────────


class TestProductEntity:
    def test_crear_producto_valido(self):
        producto = ProductEntity(id=1, name="Arroz", price=2.5, um="KG")
        assert producto.id == 1
        assert producto.name == "Arroz"
        assert producto.price == 2.5
        assert producto.um == "KG"

    def test_unidad_medida_por_defecto_es_U(self):
        producto = ProductEntity(id=1, name="Cuaderno", price=1.0)
        assert producto.um == "U"

    def test_producto_es_inmutable(self):
        producto = ProductEntity(id=1, name="Leche", price=3.0)
        with pytest.raises(Exception):
            producto.price = 5.0  # type: ignore

    def test_igualdad_entre_productos_identicos(self):
        p1 = ProductEntity(id=1, name="Leche", price=3.0)
        p2 = ProductEntity(id=1, name="Leche", price=3.0)
        assert p1 == p2

    def test_desigualdad_entre_productos_distintos(self):
        p1 = ProductEntity(id=1, name="Leche", price=3.0)
        p2 = ProductEntity(id=2, name="Agua", price=1.5)
        assert p1 != p2

    def test_producto_precio_cero(self):
        producto = ProductEntity(id=1, name="Muestra", price=0.0)
        assert producto.price == 0.0

    def test_producto_precio_decimal(self):
        producto = ProductEntity(id=1, name="Azucar", price=2.75, um="KG")
        assert producto.price == 2.75


# ─────────────────────────────────────────────
# RowEntity — Creación válida
# ─────────────────────────────────────────────


class TestRowEntityCreacion:
    def test_is_balance_true(self, product):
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
        assert fila.is_balanced is True

    def test_crear_fila_valida(self, valid_row):
        assert valid_row.id == 1
        assert valid_row.initial_stock == 100.0
        assert valid_row.input_stock == 50.0
        assert valid_row.sales_stock == 30.0
        assert valid_row.change_stock == 10.0
        assert valid_row.devolution_stock == 15.0
        assert valid_row.loss_stock == 5.0
        assert valid_row.end_stock == 105.0

    def test_crear_fila_con_todos_en_cero(self, zero_row):
        assert zero_row.end_stock == 0.0

    def test_fila_es_inmutable(self, valid_row):
        with pytest.raises(Exception):
            valid_row.initial_stock = 999.0

    def test_fila_referencia_producto_correcto(self, valid_row, product):
        assert valid_row.product == product

    def test_fila_solo_entradas_sin_salidas(self, product):
        """Cuando solo hay entradas: initial + input = end."""
        fila = RowEntity(
            id=3,
            product=product,
            initial_stock=200.0,
            input_stock=100.0,
            sales_stock=0.0,
            change_stock=0.0,
            devolution_stock=0.0,
            loss_stock=0.0,
            end_stock=300.0,
        )
        assert fila.end_stock == 300.0

    def test_fila_solo_salidas_desde_stock_inicial(self, product):
        """Cuando solo hay salidas desde stock inicial."""
        fila = RowEntity(
            id=4,
            product=product,
            initial_stock=100.0,
            input_stock=0.0,
            sales_stock=60.0,
            change_stock=20.0,
            devolution_stock=0.0,
            loss_stock=20.0,
            end_stock=0.0,
        )
        assert fila.end_stock == 0.0

    def test_devolucion_no_afecta_el_balance(self, product):
        """La devolución no forma parte de la ecuación de balance."""
        fila = RowEntity(
            id=5,
            product=product,
            initial_stock=100.0,
            input_stock=0.0,
            sales_stock=0.0,
            change_stock=0.0,
            devolution_stock=999.0,  # valor alto que no afecta balance
            loss_stock=0.0,
            end_stock=100.0,
        )
        assert fila.end_stock == 100.0


# ─────────────────────────────────────────────
# RowEntity — Validaciones de stock negativo
# ─────────────────────────────────────────────


class TestRowEntityValidacionesNegativas:
    def test_initial_stock_negativo_lanza_error(self, product):
        with pytest.raises(ValueError, match="Initial stock cannot be negative"):
            RowEntity(
                id=1,
                product=product,
                initial_stock=-1.0,
                input_stock=0.0,
                sales_stock=0.0,
                change_stock=0.0,
                devolution_stock=0.0,
                loss_stock=0.0,
                end_stock=0.0,
            )

    def test_input_stock_negativo_lanza_error(self, product):
        with pytest.raises(ValueError, match="Input stock cannot be negative"):
            RowEntity(
                id=1,
                product=product,
                initial_stock=0.0,
                input_stock=-5.0,
                sales_stock=0.0,
                change_stock=0.0,
                devolution_stock=0.0,
                loss_stock=0.0,
                end_stock=0.0,
            )

    def test_sales_stock_negativo_lanza_error(self, product):
        with pytest.raises(ValueError, match="Sales stock cannot be negative"):
            RowEntity(
                id=1,
                product=product,
                initial_stock=100.0,
                input_stock=0.0,
                sales_stock=-10.0,
                change_stock=0.0,
                devolution_stock=0.0,
                loss_stock=0.0,
                end_stock=100.0,
            )

    def test_change_stock_negativo_lanza_error(self, product):
        with pytest.raises(ValueError, match="Change stock cannot be negative"):
            RowEntity(
                id=1,
                product=product,
                initial_stock=100.0,
                input_stock=0.0,
                sales_stock=0.0,
                change_stock=-3.0,
                devolution_stock=0.0,
                loss_stock=0.0,
                end_stock=100.0,
            )

    def test_loss_stock_negativo_lanza_error(self, product):
        with pytest.raises(ValueError, match="Loss stock cannot be negative"):
            RowEntity(
                id=1,
                product=product,
                initial_stock=100.0,
                input_stock=0.0,
                sales_stock=0.0,
                change_stock=0.0,
                devolution_stock=0.0,
                loss_stock=-2.0,
                end_stock=100.0,
            )

    def test_devolution_stock_negativo_lanza_error(self, product):
        with pytest.raises(ValueError, match="Devolution stock cannot be negative"):
            RowEntity(
                id=1,
                product=product,
                initial_stock=100.0,
                input_stock=0.0,
                sales_stock=0.0,
                change_stock=0.0,
                devolution_stock=-1.0,
                loss_stock=0.0,
                end_stock=100.0,
            )

    def test_end_stock_negativo_lanza_error(self, product):
        with pytest.raises(ValueError, match="End stock cannot be negative"):
            RowEntity(
                id=1,
                product=product,
                initial_stock=0.0,
                input_stock=0.0,
                sales_stock=0.0,
                change_stock=0.0,
                devolution_stock=0.0,
                loss_stock=0.0,
                end_stock=-1.0,
            )


# ─────────────────────────────────────────────
# RowEntity — Validación de ecuación de balance
# ─────────────────────────────────────────────


class TestRowEntityBalance:
    def test_balance_correcto_no_lanza_error(self, product):
        """Verifica que un balance correcto no lanza excepción."""
        fila = RowEntity(
            id=1,
            product=product,
            initial_stock=100.0,
            input_stock=50.0,
            sales_stock=30.0,
            change_stock=10.0,
            devolution_stock=0.0,
            loss_stock=5.0,
            end_stock=105.0,
        )
        assert fila.end_stock == 105.0

    def test_balance_con_solo_perdidas(self, product):
        """initial - loss = end."""
        fila = RowEntity(
            id=1,
            product=product,
            initial_stock=50.0,
            input_stock=0.0,
            sales_stock=0.0,
            change_stock=0.0,
            devolution_stock=0.0,
            loss_stock=50.0,
            end_stock=0.0,
        )
        assert fila.end_stock == 0.0
