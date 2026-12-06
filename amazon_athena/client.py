from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.calculation_execution import CalculationExecution
from .apis.capacity_reservation_api import CapacityReservationApi
from .apis.data_catalogs import DataCatalogs
from .apis.databases import Databases
from .apis.named_queries import NamedQueries
from .apis.notebook import Notebook
from .apis.notebook_metadata_api import NotebookMetadataApi
from .apis.operations import Operations
from .apis.prepared_statements import PreparedStatements
from .apis.query_executions import QueryExecutions
from .apis.session import Session
from .apis.system_table_configuration import SystemTableConfiguration
from .apis.table_metadata_api import TableMetadataApi
from .apis.tags import Tags
from .apis.work_groups import WorkGroups
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonAthenaClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonAthenaClient(BaseAmazonAthenaClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonAthenaClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_ATHENA_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def calculation_execution(self) -> CalculationExecution:
        return CalculationExecution(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_reservation_api(self) -> CapacityReservationApi:
        return CapacityReservationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def data_catalogs(self) -> DataCatalogs:
        return DataCatalogs(self._raw_client, self._server, self._auth)

    @cached_property
    def databases(self) -> Databases:
        return Databases(self._raw_client, self._server, self._auth)

    @cached_property
    def named_queries(self) -> NamedQueries:
        return NamedQueries(self._raw_client, self._server, self._auth)

    @cached_property
    def notebook(self) -> Notebook:
        return Notebook(self._raw_client, self._server, self._auth)

    @cached_property
    def notebook_metadata_api(self) -> NotebookMetadataApi:
        return NotebookMetadataApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def prepared_statements(self) -> PreparedStatements:
        return PreparedStatements(self._raw_client, self._server, self._auth)

    @cached_property
    def query_executions(self) -> QueryExecutions:
        return QueryExecutions(self._raw_client, self._server, self._auth)

    @cached_property
    def session(self) -> Session:
        return Session(self._raw_client, self._server, self._auth)

    @cached_property
    def system_table_configuration(self) -> SystemTableConfiguration:
        return SystemTableConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def table_metadata_api(self) -> TableMetadataApi:
        return TableMetadataApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def work_groups(self) -> WorkGroups:
        return WorkGroups(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonAthenaClient
