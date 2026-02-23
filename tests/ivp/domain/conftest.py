import pytest

from src.ivp.domain.entities import ProductEntity, RowEntity


@pytest.fixture
def product():
    """Producto base para reusar en los tests."""
    return ProductEntity(id=1, name="Producto Test", price=100.0, um="U")


@pytest.fixture
def product_kg():
    """Producto con unidad de medida KG."""
    return ProductEntity(id=2, name="Producto KG", price=50.0, um="KG")


@pytest.fixture
def valid_row(product):
    """
    Fila válida que cumple la ecuación de balance:
    initial_stock + input_stock - sales_stock - change_stock - loss_stock = end_stock
    100 + 50 - 30 - 10 - 5 = 105
    """
    return RowEntity(
        id=1,
        product=product,
        initial_stock=100.0,
        input_stock=50.0,
        sales_stock=30.0,
        change_stock=10.0,
        devolution_stock=15.0,
        loss_stock=5.0,
        end_stock=105.0,
    )


@pytest.fixture
def zero_row(product):
    """Fila con todos los stocks en cero."""
    return RowEntity(
        id=2,
        product=product,
        initial_stock=0.0,
        input_stock=0.0,
        sales_stock=0.0,
        change_stock=0.0,
        devolution_stock=0.0,
        loss_stock=0.0,
        end_stock=0.0,
    )
