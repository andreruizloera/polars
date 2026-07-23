from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING

import polars as pl
from polars.series.utils import _is_empty_method
from polars.testing import assert_frame_equal

if TYPE_CHECKING:
    from polars import Series


def test_is_empty_method() -> None:
    def empty_with_docstring() -> Series:
        """Docstring."""

    def empty_without_docstring() -> Series:
        pass

    def non_empty_return_int() -> int:
        """Docstring."""
        return 5

    def non_empty_return_str() -> str:
        """Docstring."""
        return "5"

    assert _is_empty_method(empty_with_docstring)
    assert _is_empty_method(empty_without_docstring)
    assert not _is_empty_method(non_empty_return_int)  # type: ignore[arg-type]
    assert not _is_empty_method(non_empty_return_str)  # type: ignore[arg-type]


def test_expr_dispatch_tz_aware_datetime_28347() -> None:
    # https://github.com/pola-rs/polars/issues/28347
    ts = datetime.fromtimestamp(9433200, tz=timezone.utc)
    df = pl.DataFrame({"utc_timestamp": [ts]})
    expected = pl.select(
        pl.lit(ts).cast(pl.Datetime("us", "UTC")).alias("utc_timestamp")
    )
    assert_frame_equal(df, expected)
