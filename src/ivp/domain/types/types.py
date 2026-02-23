from __future__ import annotations

from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.ivp.domain.entities import RowEntity


class ImportType(Enum):
    INITIAL = (lambda x: x.initial_stock * x.product.price,)
    INPUT = (lambda x: x.input_stock * x.product.price,)
    SALES = (lambda x: x.sales_stock * x.product.price,)
    CHANGE = (lambda x: x.change_stock * x.product.price,)
    DEVOLUTION = (lambda x: x.devolution_stock * x.product.price,)
    LOSS = (lambda x: x.loss_stock * x.product.price,)
    END = (lambda x: x.end_stock * x.product.price,)

    def __call__(self, row: RowEntity) -> float:
        return self.value[0](row)
