from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calculation_configuration import CalculationConfiguration, CalculationConfigurationDict


class StartCalculationExecutionRequest(SdkBaseModel):
    session_id: str = Field(alias="SessionId")
    """The session ID."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the calculation."""

    calculation_configuration: Optional[CalculationConfiguration] = Field(
        default=UNSET, alias="CalculationConfiguration"
    )
    code_block: Optional[str] = Field(default=UNSET, alias="CodeBlock")
    """A string that contains the code of the calculation. Use this parameter instead of
    CalculationConfiguration$CodeBlock, which is deprecated."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique case-sensitive string used to ensure the request to create the calculation is idempotent (executes only
    once). If another StartCalculationExecutionRequest is received, the same response is returned and another
    calculation is not created. If a parameter has changed, an error is returned. This token is listed as not required
    because Amazon Web Services SDKs (for example the Amazon Web Services SDK for Java) auto-generate the token for
    users. If you are not using the Amazon Web Services SDK or the Amazon Web Services CLI, you must provide this token
    or the action will fail."""


class StartCalculationExecutionRequestDict(TypedDict):
    session_id: str
    description: NotRequired[str]
    calculation_configuration: NotRequired[CalculationConfigurationDict]
    code_block: NotRequired[str]
    client_request_token: NotRequired[str]
