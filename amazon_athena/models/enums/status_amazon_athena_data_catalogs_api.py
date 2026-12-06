from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonAthenaDataCatalogsApi(str, Enum):
    """The status of the creation or deletion of the data catalog. The LAMBDA, GLUE, and HIVE data catalog types are
    created synchronously. Their status is either CREATE_COMPLETE or CREATE_FAILED. The FEDERATED data catalog type is
    created asynchronously. Data catalog creation status: CREATE_IN_PROGRESS: Federated data catalog creation in
    progress. CREATE_COMPLETE: Data catalog creation complete. CREATE_FAILED: Data catalog could not be created.
    CREATE_FAILED_CLEANUP_IN_PROGRESS: Federated data catalog creation failed and is being removed.
    CREATE_FAILED_CLEANUP_COMPLETE: Federated data catalog creati"""

    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_COMPLETE = "CREATE_COMPLETE"
    CREATE_FAILED = "CREATE_FAILED"
    CREATE_FAILED_CLEANUP_IN_PROGRESS = "CREATE_FAILED_CLEANUP_IN_PROGRESS"
    CREATE_FAILED_CLEANUP_COMPLETE = "CREATE_FAILED_CLEANUP_COMPLETE"
    CREATE_FAILED_CLEANUP_FAILED = "CREATE_FAILED_CLEANUP_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    DELETE_COMPLETE = "DELETE_COMPLETE"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusAmazonAthenaDataCatalogsApiOrStr: TypeAlias = Annotated[
    StatusAmazonAthenaDataCatalogsApi | str, open_enum_validator(StatusAmazonAthenaDataCatalogsApi)
]
