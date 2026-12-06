from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classification import Classification, ClassificationDict


class EngineConfiguration(SdkBaseModel):
    coordinator_dpu_size: Optional[int] = Field(default=UNSET, alias="CoordinatorDpuSize")
    """The number of DPUs to use for the coordinator. A coordinator is a special executor that orchestrates processing
    work and manages other executors in a notebook session. The default is 1."""

    max_concurrent_dpus: Optional[int] = Field(default=UNSET, alias="MaxConcurrentDpus")
    """The maximum number of DPUs that can run concurrently."""

    default_executor_dpu_size: Optional[int] = Field(default=UNSET, alias="DefaultExecutorDpuSize")
    """The default number of DPUs to use for executors. An executor is the smallest unit of compute that a notebook
    session can request from Athena. The default is 1."""

    additional_configs: Optional[dict[str, str]] = Field(default=UNSET, alias="AdditionalConfigs")
    """Contains additional notebook engine MAP parameter mappings in the form of key-value pairs. To specify an Athena
    notebook that the Jupyter server will download and serve, specify a value for the
    StartSessionRequest$NotebookVersion field, and then add a key named NotebookId to AdditionalConfigs that has the
    value of the Athena notebook ID."""

    spark_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="SparkProperties")
    """Specifies custom jar files and Spark properties for use cases like cluster encryption, table formats, and general
    Spark tuning."""

    classifications: Optional[list[Classification]] = Field(default=UNSET, alias="Classifications")
    """The configuration classifications that can be specified for the engine."""


class EngineConfigurationDict(TypedDict):
    coordinator_dpu_size: NotRequired[int]
    max_concurrent_dpus: NotRequired[int]
    default_executor_dpu_size: NotRequired[int]
    additional_configs: NotRequired[dict[str, str]]
    spark_properties: NotRequired[dict[str, str]]
    classifications: NotRequired[list[ClassificationDict]]
