from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CalculationResult(SdkBaseModel):
    std_out_s3_uri: Optional[str] = Field(default=UNSET, alias="StdOutS3Uri")
    """The Amazon S3 location of the stdout file for the calculation."""

    std_error_s3_uri: Optional[str] = Field(default=UNSET, alias="StdErrorS3Uri")
    """The Amazon S3 location of the stderr error messages file for the calculation."""

    result_s3_uri: Optional[str] = Field(default=UNSET, alias="ResultS3Uri")
    """The Amazon S3 location of the folder for the calculation results."""

    result_type: Optional[str] = Field(default=UNSET, alias="ResultType")
    """The data format of the calculation result."""


class CalculationResultDict(TypedDict):
    std_out_s3_uri: NotRequired[str]
    std_error_s3_uri: NotRequired[str]
    result_s3_uri: NotRequired[str]
    result_type: NotRequired[str]
