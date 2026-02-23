from dataclasses import dataclass, field, replace

from src.ivp.domain.types.types import ImportType


@dataclass(frozen=True)
class ProductEntity:
    id: int
    name: str
    price: float
    um: str = field(default="U")

    def __post_init__(self):
        if not self.name:
            raise ValueError("Product name cannot be empty")
        if self.price < 0:
            raise ValueError("Product price cannot be negative")
        if not self.um:
            raise ValueError("Product unit of measure cannot be empty")

    def set_id(self, id: int) -> "ProductEntity":
        return replace(self, id=id)

    def set_name(self, name: str) -> "ProductEntity":
        return replace(self, name=name)

    def set_price(self, price: float) -> "ProductEntity":
        return replace(self, price=price)

    def set_um(self, um: str) -> "ProductEntity":
        return replace(self, um=um)


@dataclass(frozen=True)
class RowEntity:
    id: int
    product: ProductEntity
    initial_stock: float
    input_stock: float
    sales_stock: float
    change_stock: float
    devolution_stock: float
    loss_stock: float
    end_stock: float
    has_error: bool = field(default=False)

    def __post_init__(self):
        if self.initial_stock < 0:
            raise ValueError("Initial stock cannot be negative")
        if self.input_stock < 0:
            raise ValueError("Input stock cannot be negative")
        if self.sales_stock < 0:
            raise ValueError("Sales stock cannot be negative")
        if self.change_stock < 0:
            raise ValueError("Change stock cannot be negative")
        if self.loss_stock < 0:
            raise ValueError("Loss stock cannot be negative")
        if self.devolution_stock < 0:
            raise ValueError("Devolution stock cannot be negative")
        if self.end_stock < 0:
            raise ValueError("End stock cannot be negative")

    @property
    def is_balanced(self) -> bool:
        return (
            self.initial_stock
            + self.input_stock
            - self.sales_stock
            - self.devolution_stock
            - self.change_stock
            - self.loss_stock
            == self.end_stock
        )

    def set_id(self, id: int) -> "RowEntity":
        return replace(self, id=id)

    def set_product(self, product: ProductEntity) -> "RowEntity":
        return replace(self, product=product)

    def set_initial_stock(self, initial_stock: float) -> "RowEntity":
        return replace(self, initial_stock=initial_stock)

    def set_input_stock(self, input_stock: float) -> "RowEntity":
        return replace(self, input_stock=input_stock)

    def set_sales_stock(self, sales_stock: float) -> "RowEntity":
        return replace(self, sales_stock=sales_stock)

    def set_change_stock(self, change_stock: float) -> "RowEntity":
        return replace(self, change_stock=change_stock)

    def set_devolution_stock(self, devolution_stock: float) -> "RowEntity":
        return replace(self, devolution_stock=devolution_stock)

    def set_loss_stock(self, loss_stock: float) -> "RowEntity":
        return replace(self, loss_stock=loss_stock)

    def set_end_stock(self, end_stock: float) -> "RowEntity":
        return replace(self, end_stock=end_stock)

    def set_has_error(self, has_error: bool) -> "RowEntity":
        return replace(self, has_error=has_error)

    def calculate_import(self, import_type: ImportType):
        return import_type.value[0](self)
