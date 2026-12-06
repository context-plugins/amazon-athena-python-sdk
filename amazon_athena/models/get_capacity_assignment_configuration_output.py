from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .capacity_assignment_configuration import CapacityAssignmentConfiguration, CapacityAssignmentConfigurationDict


class GetCapacityAssignmentConfigurationOutput(SdkBaseModel):
    capacity_assignment_configuration: CapacityAssignmentConfiguration = Field(alias="CapacityAssignmentConfiguration")


class GetCapacityAssignmentConfigurationOutputDict(TypedDict):
    capacity_assignment_configuration: CapacityAssignmentConfigurationDict
