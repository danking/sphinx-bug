from .type_aliases import TypeAliasX
import pyarrow


def foo(x: TypeAliasX) -> pyarrow.RecordBatchReader:
    "Some docs"
