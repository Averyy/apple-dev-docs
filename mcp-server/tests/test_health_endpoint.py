#!/usr/bin/env python3
"""
Unit tests for health endpoint and related functions.

These tests call actual code and verify real behavior.
"""

import pytest
from unittest.mock import MagicMock, patch
from pathlib import Path
import tempfile
import os
from datetime import datetime, timedelta, timezone
from typing import Any, List, Optional


class MockDocument:
    """Mock Meilisearch Document object (has __iter__ but no .get())."""
    def __init__(self, data: dict):
        for key, value in data.items():
            setattr(self, key, value)

    def __iter__(self):
        return iter(self.__dict__.items())


class MockStats:
    """Mock Meilisearch stats response."""
    def __init__(self, number_of_documents=0, is_indexing=False):
        self.number_of_documents = number_of_documents
        self.is_indexing = is_indexing


class TestGetIndexMetadata:
    """Test get_index_metadata function."""

    @patch('apple_docs_mcp.meili_client')
    def test_converts_document_to_dict(self, mock_client):
        """Must convert Meilisearch Document to dict (Document has no .get())."""
        mock_index = MagicMock()
        mock_index.get_document.return_value = MockDocument({
            "id": "index_metadata",
            "last_indexed": "2026-01-10T12:00:00Z"
        })
        mock_client.index.return_value = mock_index

        from apple_docs_mcp import get_index_metadata
        result = get_index_metadata()

        # Key test: result must support .get() which Document doesn't have
        assert result.get("last_indexed") == "2026-01-10T12:00:00Z"
        assert result.get("nonexistent") is None  # .get() with default

    @patch('apple_docs_mcp.meili_client', None)
    def test_returns_none_without_client(self):
        """Returns None when Meilisearch unavailable."""
        from apple_docs_mcp import get_index_metadata
        assert get_index_metadata() is None


class TestHealthEndpoint:
    """Test the actual health endpoint behavior."""

    @pytest.mark.asyncio
    async def test_healthy_when_docs_above_threshold(self):
        """Status is 'healthy' only when docs >= MINIMUM_EXPECTED_DOCS."""
        from apple_docs_mcp import MINIMUM_EXPECTED_DOCS

        with patch('apple_docs_mcp.meili_index') as mock_index, \
             patch('apple_docs_mcp.meili_client') as mock_client, \
             patch('apple_docs_mcp.get_index_metadata') as mock_meta:

            # Exactly at threshold should be healthy
            mock_client.index.return_value.get_stats.return_value = MockStats(
                number_of_documents=MINIMUM_EXPECTED_DOCS,
                is_indexing=False
            )
            mock_index.search.return_value = {"facetDistribution": {"framework": {"SwiftUI": 100}}}
            mock_client.get_tasks.return_value = MagicMock(results=[])
            mock_meta.return_value = None

            from apple_docs_mcp import health_check
            response = await health_check(MagicMock())

            assert response.status_code == 200
            import json
            body = json.loads(response.body)
            assert body["status"] == "healthy"
            assert body["documents"] == MINIMUM_EXPECTED_DOCS

    @pytest.mark.asyncio
    async def test_degraded_when_docs_below_threshold(self):
        """Status is 'degraded' when docs < MINIMUM_EXPECTED_DOCS."""
        from apple_docs_mcp import MINIMUM_EXPECTED_DOCS

        with patch('apple_docs_mcp.meili_index') as mock_index, \
             patch('apple_docs_mcp.meili_client') as mock_client, \
             patch('apple_docs_mcp.get_index_metadata') as mock_meta:

            # One below threshold should be degraded
            docs_count = MINIMUM_EXPECTED_DOCS - 1
            mock_client.index.return_value.get_stats.return_value = MockStats(
                number_of_documents=docs_count,
                is_indexing=False
            )
            mock_index.search.return_value = {"facetDistribution": {"framework": {}}}
            mock_client.get_tasks.return_value = MagicMock(results=[])
            mock_meta.return_value = None

            from apple_docs_mcp import health_check
            response = await health_check(MagicMock())

            assert response.status_code == 503
            import json
            body = json.loads(response.body)
            assert body["status"] == "degraded"
            assert body["documents"] == docs_count

    @pytest.mark.asyncio
    async def test_indexing_takes_priority_over_degraded(self):
        """'indexing' status takes priority even when docs are low."""
        from apple_docs_mcp import MINIMUM_EXPECTED_DOCS

        with patch('apple_docs_mcp.meili_index') as mock_index, \
             patch('apple_docs_mcp.meili_client') as mock_client, \
             patch('apple_docs_mcp.get_index_metadata') as mock_meta:

            # Low docs but actively indexing
            mock_client.index.return_value.get_stats.return_value = MockStats(
                number_of_documents=50000,  # Way below threshold
                is_indexing=True
            )
            mock_index.search.return_value = {"facetDistribution": {"framework": {}}}
            mock_client.get_tasks.return_value = MagicMock(results=[])
            mock_meta.return_value = None

            from apple_docs_mcp import health_check
            response = await health_check(MagicMock())

            import json
            body = json.loads(response.body)
            # Should be "indexing" NOT "degraded" even though docs < threshold
            assert body["status"] == "indexing"
            assert body["is_indexing"] is True
            assert "progress" in body

    @pytest.mark.asyncio
    async def test_unhealthy_when_meilisearch_disconnected(self):
        """'unhealthy' when meili_index is None."""
        with patch('apple_docs_mcp.meili_index', None):
            from apple_docs_mcp import health_check
            response = await health_check(MagicMock())

            assert response.status_code == 503
            import json
            body = json.loads(response.body)
            assert body["status"] == "unhealthy"
            assert body["meilisearch"] == "disconnected"

    @pytest.mark.asyncio
    async def test_unhealthy_when_meilisearch_stops_answering_after_startup(self):
        """The client was created at startup; when Meilisearch then stops answering (or
        answers a 5xx), /health is 503 'unhealthy' (not 'degraded' with 'connected'). A
        reachable Meilisearch without the index (a fresh volume before its first build
        is swapped in) stays 'degraded'."""
        from meilisearch.errors import MeilisearchApiError, MeilisearchCommunicationError
        import json
        import requests

        from apple_docs_mcp import health_check

        with patch('apple_docs_mcp.meili_index') as mock_index, \
             patch('apple_docs_mcp.meili_client') as mock_client, \
             patch('apple_docs_mcp.get_index_metadata', return_value=None):
            mock_index.search.return_value = {"facetDistribution": {}}
            mock_client.get_tasks.return_value = MagicMock(results=[])

            mock_client.health.side_effect = MeilisearchCommunicationError("connection refused")
            mock_client.index.return_value.get_stats.side_effect = MeilisearchCommunicationError("connection refused")
            response = await health_check(MagicMock())
            body = json.loads(response.body)
            assert response.status_code == 503
            assert body["status"] == "unhealthy"
            assert body["meilisearch"] == "unreachable"

            # a connection cut mid-response is a bare requests error
            mock_client.index.return_value.get_stats.side_effect = requests.exceptions.ChunkedEncodingError("reset")
            response = await health_check(MagicMock())
            assert response.status_code == 503
            assert json.loads(response.body)["status"] == "unhealthy"

            def api_error(status: int, code: str) -> MeilisearchApiError:
                return MeilisearchApiError("x", MagicMock(status_code=status, text=json.dumps({"code": code})))

            mock_client.index.return_value.get_stats.side_effect = api_error(500, "internal")
            response = await health_check(MagicMock())
            body = json.loads(response.body)
            assert response.status_code == 503
            assert body["status"] == "unhealthy"
            assert body["meilisearch"] == "error"

            mock_client.index.return_value.get_stats.side_effect = api_error(404, "index_not_found")
            response = await health_check(MagicMock())
            body = json.loads(response.body)
            assert response.status_code == 503
            assert body["status"] == "degraded"
            assert body["meilisearch"] == "connected"
            assert body["documents"] == 0

    @pytest.mark.asyncio
    async def test_timestamps_come_from_actual_sources(self):
        """Verify timestamps are passed through from their actual sources."""
        from apple_docs_mcp import MINIMUM_EXPECTED_DOCS

        test_docs_updated = "2026-01-20T08:26:12Z"
        test_last_indexed = "2026-01-21T16:10:00Z"
        test_last_index_full = "2026-01-14T08:00:00Z"
        test_build_time = "2026-01-21T16:05:38Z"

        with patch('apple_docs_mcp.meili_index') as mock_index, \
             patch('apple_docs_mcp.meili_client') as mock_client, \
             patch('apple_docs_mcp.get_index_metadata') as mock_meta, \
             patch('apple_docs_mcp.DOCS_UPDATED', test_docs_updated), \
             patch('apple_docs_mcp.BUILD_TIME', test_build_time):

            mock_client.index.return_value.get_stats.return_value = MockStats(
                number_of_documents=MINIMUM_EXPECTED_DOCS,
                is_indexing=False
            )
            mock_index.search.return_value = {"facetDistribution": {"framework": {"SwiftUI": 100}}}
            mock_client.get_tasks.return_value = MagicMock(results=[])

            # Metadata contains last_indexed and last_index_full from Meilisearch
            mock_meta.return_value = {
                "last_indexed": test_last_indexed,
                "last_index_full": test_last_index_full
            }

            from apple_docs_mcp import health_check
            response = await health_check(MagicMock())

            import json
            body = json.loads(response.body)

            # Verify values come from the mocked sources
            assert body["docs_updated"] == test_docs_updated
            assert body["last_indexed"] == test_last_indexed
            assert body["last_index_full"] == test_last_index_full
            assert body["image_built"] == test_build_time

    @pytest.mark.asyncio
    async def test_timestamps_omitted_when_sources_empty(self):
        """Timestamps should NOT appear if source returns None/unknown."""
        from apple_docs_mcp import MINIMUM_EXPECTED_DOCS

        with patch('apple_docs_mcp.meili_index') as mock_index, \
             patch('apple_docs_mcp.meili_client') as mock_client, \
             patch('apple_docs_mcp.get_index_metadata') as mock_meta, \
             patch('apple_docs_mcp.DOCS_UPDATED', "unknown"), \
             patch('apple_docs_mcp.BUILD_TIME', "unknown"):

            mock_client.index.return_value.get_stats.return_value = MockStats(
                number_of_documents=MINIMUM_EXPECTED_DOCS,
                is_indexing=False
            )
            mock_index.search.return_value = {"facetDistribution": {"framework": {"SwiftUI": 100}}}
            mock_client.get_tasks.return_value = MagicMock(results=[])
            mock_meta.return_value = None  # No metadata

            from apple_docs_mcp import health_check
            response = await health_check(MagicMock())

            import json
            body = json.loads(response.body)

            # These should NOT be in response
            assert "docs_updated" not in body
            assert "last_indexed" not in body
            assert "last_index_full" not in body
            assert "image_built" not in body

    @pytest.mark.asyncio
    async def test_progress_percentage_calculated_correctly(self):
        """Progress should be (current_docs / expected_docs) * 100."""
        from apple_docs_mcp import EXPECTED_FULL_INDEX_SIZE

        with patch('apple_docs_mcp.meili_index') as mock_index, \
             patch('apple_docs_mcp.meili_client') as mock_client, \
             patch('apple_docs_mcp.get_index_metadata') as mock_meta:

            # 50% of expected docs
            half_docs = EXPECTED_FULL_INDEX_SIZE // 2
            mock_client.index.return_value.get_stats.return_value = MockStats(
                number_of_documents=half_docs,
                is_indexing=True
            )
            mock_index.search.return_value = {"facetDistribution": {"framework": {}}}
            mock_client.get_tasks.return_value = MagicMock(results=[])
            mock_meta.return_value = None

            from apple_docs_mcp import health_check
            response = await health_check(MagicMock())

            import json
            body = json.loads(response.body)

            # Should be approximately 50%
            assert body["progress"] == "50%"

    @pytest.mark.asyncio
    @pytest.mark.parametrize("task_age,expected", [(None, "healthy"), (60, "indexing"), (211, "healthy")])
    async def test_task_check_is_scoped_to_the_live_index(self, task_age: Optional[int], expected: str) -> None:
        """Only the live index's add tasks count: a rebuild's adds to apple-docs-build
        and the indexer's apple-docs-meta write on every start never show as indexing,
        while the live index's own last add (an update, or a swapped-in build's adds)
        does for 3.5 min."""
        from apple_docs_mcp import MINIMUM_EXPECTED_DOCS, INDEX_NAME

        with patch('apple_docs_mcp.meili_index') as mock_index, \
             patch('apple_docs_mcp.meili_client') as mock_client, \
             patch('apple_docs_mcp.get_index_metadata') as mock_meta:

            mock_client.index.return_value.get_stats.return_value = MockStats(
                number_of_documents=MINIMUM_EXPECTED_DOCS,
                is_indexing=False
            )
            mock_index.search.return_value = {"facetDistribution": {"framework": {"SwiftUI": 100}}}
            results: List[Any] = []
            if task_age is not None:
                finished = datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(seconds=task_age)
                results = [MagicMock(status="succeeded", finished_at=finished)]
            mock_client.get_tasks.return_value = MagicMock(results=results)
            mock_meta.return_value = None

            from apple_docs_mcp import health_check
            response = await health_check(MagicMock())

            mock_client.get_tasks.assert_called_once_with({
                "types": ["documentAdditionOrUpdate"],
                "indexUids": [INDEX_NAME],
                "limit": 1
            })
            # its GET goes through its own index object, never the one searches share
            mock_client.index.assert_called_with(INDEX_NAME)
            mock_index.get_stats.assert_not_called()
            assert INDEX_NAME == "apple-docs"
            import json
            body = json.loads(response.body)
            assert body["status"] == expected
            assert response.status_code == (200 if expected == "healthy" else 503)


class TestConfiguration:
    """Test configuration is read correctly from environment."""

    def test_minimum_docs_defaults_to_290k(self):
        """Without env var, MINIMUM_EXPECTED_DOCS should be 363000 (~90% of corpus)."""
        with patch.dict(os.environ, {}, clear=False):
            env_val = os.environ.pop("MIN_EXPECTED_DOCS", None)
            try:
                import importlib
                import apple_docs_mcp
                importlib.reload(apple_docs_mcp)
                assert apple_docs_mcp.MINIMUM_EXPECTED_DOCS == 363000
            finally:
                if env_val:
                    os.environ["MIN_EXPECTED_DOCS"] = env_val

    def test_minimum_docs_reads_from_env(self):
        """MIN_EXPECTED_DOCS env var should override default."""
        with patch.dict(os.environ, {"MIN_EXPECTED_DOCS": "150000"}):
            import importlib
            import apple_docs_mcp
            importlib.reload(apple_docs_mcp)
            assert apple_docs_mcp.MINIMUM_EXPECTED_DOCS == 150000

    def test_build_time_defaults_to_unknown(self):
        """Without env var, BUILD_TIME should be 'unknown'."""
        with patch.dict(os.environ, {}, clear=False):
            env_val = os.environ.pop("BUILD_TIME", None)
            try:
                import importlib
                import apple_docs_mcp
                importlib.reload(apple_docs_mcp)
                assert apple_docs_mcp.BUILD_TIME == "unknown"
            finally:
                if env_val:
                    os.environ["BUILD_TIME"] = env_val

    def test_build_time_reads_from_env(self):
        """BUILD_TIME env var should be used."""
        test_time = "2026-01-21T12:00:00Z"
        with patch.dict(os.environ, {"BUILD_TIME": test_time}):
            import importlib
            import apple_docs_mcp
            importlib.reload(apple_docs_mcp)
            assert apple_docs_mcp.BUILD_TIME == test_time

    def test_docs_updated_defaults_to_unknown(self):
        """Without env var, DOCS_UPDATED should be 'unknown'."""
        with patch.dict(os.environ, {}, clear=False):
            env_val = os.environ.pop("DOCS_UPDATED", None)
            try:
                import importlib
                import apple_docs_mcp
                importlib.reload(apple_docs_mcp)
                assert apple_docs_mcp.DOCS_UPDATED == "unknown"
            finally:
                if env_val:
                    os.environ["DOCS_UPDATED"] = env_val

    def test_docs_updated_reads_from_env(self):
        """DOCS_UPDATED env var should be used."""
        test_time = "2026-01-20T08:26:12Z"
        with patch.dict(os.environ, {"DOCS_UPDATED": test_time}):
            import importlib
            import apple_docs_mcp
            importlib.reload(apple_docs_mcp)
            assert apple_docs_mcp.DOCS_UPDATED == test_time


def test_connecting_reads_the_document_count_through_its_own_index_object() -> None:
    """init_meilisearch also reconnects while searches run (after a timeout or a failed
    health check). The client keeps one headers dict per index object, and a GET drops its
    Content-Type, so a GET on the index the searches share could send a search without
    one (415): the count goes through an index object of its own, and multi-searches
    through a client of their own that no GET uses."""
    import apple_docs_mcp
    clients = [MagicMock(), MagicMock()]
    for client in clients:
        client.health.return_value = {"status": "available"}
        client.index.side_effect = lambda uid: MagicMock()
    with patch.object(apple_docs_mcp.meilisearch, "Client", side_effect=clients) as make, \
         patch.object(apple_docs_mcp, "meili_client", None), \
         patch.object(apple_docs_mcp, "meili_index", None), \
         patch.object(apple_docs_mcp, "meili_search_client", None), \
         patch.object(apple_docs_mcp, "_last_health_check", 0.0):
        assert apple_docs_mcp.init_meilisearch() is True
        apple_docs_mcp.meili_index.get_stats.assert_not_called()
        assert clients[0].index.call_count == 2
        assert apple_docs_mcp.meili_search_client is not apple_docs_mcp.meili_client
        clients[1].multi_search.return_value = {"results": [{"hits": []}]}
        with patch.object(apple_docs_mcp, "ensure_meilisearch_connection", lambda: True):
            assert apple_docs_mcp.safe_multi_search([("a", {})]) == [{"hits": []}]
        clients[1].multi_search.assert_called_once()
        clients[0].multi_search.assert_not_called()
        # Replies are uncompressed from a Meilisearch on this host
        assert make.call_args.kwargs["custom_headers"] == {"Accept-Encoding": "identity"}


def test_a_remote_meilisearch_keeps_compressed_replies() -> None:
    import apple_docs_mcp
    for url, loopback in (("http://localhost:7700", True), ("http://127.0.0.1:7700", True),
                          ("http://[::1]:7700", True), ("https://meili.example.com", False),
                          ("http://10.0.0.5:7700", False)):
        with patch.object(apple_docs_mcp, "MEILISEARCH_URL", url):
            assert (apple_docs_mcp.meilisearch_headers() is not None) is loopback, url


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
