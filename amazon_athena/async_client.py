from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.calculation_execution import AsyncCalculationExecution
from .apis.capacity_reservation_api import AsyncCapacityReservationApi
from .apis.data_catalogs import AsyncDataCatalogs
from .apis.databases import AsyncDatabases
from .apis.named_queries import AsyncNamedQueries
from .apis.notebook import AsyncNotebook
from .apis.notebook_metadata_api import AsyncNotebookMetadataApi
from .apis.operations import AsyncOperations
from .apis.prepared_statements import AsyncPreparedStatements
from .apis.query_executions import AsyncQueryExecutions
from .apis.session import AsyncSession
from .apis.system_table_configuration import AsyncSystemTableConfiguration
from .apis.table_metadata_api import AsyncTableMetadataApi
from .apis.tags import AsyncTags
from .apis.work_groups import AsyncWorkGroups
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonAthenaClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonAthenaClient(BaseAmazonAthenaClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def calculation_execution(self) -> AsyncCalculationExecution:
        return AsyncCalculationExecution(self._raw_client, self._server, self._auth)

    @cached_property
    def capacity_reservation_api(self) -> AsyncCapacityReservationApi:
        return AsyncCapacityReservationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def data_catalogs(self) -> AsyncDataCatalogs:
        return AsyncDataCatalogs(self._raw_client, self._server, self._auth)

    @cached_property
    def databases(self) -> AsyncDatabases:
        return AsyncDatabases(self._raw_client, self._server, self._auth)

    @cached_property
    def named_queries(self) -> AsyncNamedQueries:
        return AsyncNamedQueries(self._raw_client, self._server, self._auth)

    @cached_property
    def notebook(self) -> AsyncNotebook:
        return AsyncNotebook(self._raw_client, self._server, self._auth)

    @cached_property
    def notebook_metadata_api(self) -> AsyncNotebookMetadataApi:
        return AsyncNotebookMetadataApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def prepared_statements(self) -> AsyncPreparedStatements:
        return AsyncPreparedStatements(self._raw_client, self._server, self._auth)

    @cached_property
    def query_executions(self) -> AsyncQueryExecutions:
        return AsyncQueryExecutions(self._raw_client, self._server, self._auth)

    @cached_property
    def session(self) -> AsyncSession:
        return AsyncSession(self._raw_client, self._server, self._auth)

    @cached_property
    def system_table_configuration(self) -> AsyncSystemTableConfiguration:
        return AsyncSystemTableConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def table_metadata_api(self) -> AsyncTableMetadataApi:
        return AsyncTableMetadataApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def work_groups(self) -> AsyncWorkGroups:
        return AsyncWorkGroups(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonAthenaClient
