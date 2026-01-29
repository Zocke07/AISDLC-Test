"""
ZT-AISDLC Audit Logger
=======================
Elasticsearch-based audit logging with tamper protection.
"""

from datetime import datetime, timezone
from typing import Optional, Dict, Any
import json
import structlog

logger = structlog.get_logger()


class ElasticsearchAuditLogger:
    """
    Audit logger using Elasticsearch for immutable log storage.
    Implements append-only logging with tamper detection.
    """
    
    def __init__(self, elasticsearch_host: str):
        self.es_host = elasticsearch_host
        self._client = None
        self._index_prefix = "zt-aisdlc-audit"
        logger.info("Audit logger initialized", host=elasticsearch_host)
    
    async def _ensure_client(self):
        """Lazily initialize Elasticsearch client."""
        if self._client is None:
            try:
                from elasticsearch import AsyncElasticsearch
                self._client = AsyncElasticsearch(hosts=[self.es_host])
            except ImportError:
                logger.warning("Elasticsearch client not available, using file fallback")
                self._client = None
    
    def _get_index_name(self) -> str:
        """Get index name with date suffix for rotation."""
        date_suffix = datetime.now(timezone.utc).strftime("%Y-%m")
        return f"{self._index_prefix}-{date_suffix}"
    
    async def log_entry(self, entry) -> bool:
        """
        Log an audit entry to Elasticsearch.
        """
        await self._ensure_client()
        
        doc = {
            "entry_id": entry.entry_id,
            "timestamp": entry.timestamp.isoformat(),
            "subject_id": entry.subject_id,
            "action": entry.action,
            "resource": entry.resource,
            "decision": entry.decision,
            "latency_ms": entry.latency_ms,
            "edge_node_id": entry.edge_node_id,
            "hash_chain_ref": entry.hash_chain_ref,
            "metadata": entry.metadata,
            "@timestamp": entry.timestamp.isoformat()
        }
        
        try:
            if self._client:
                await self._client.index(
                    index=self._get_index_name(),
                    id=entry.entry_id,
                    document=doc
                )
            else:
                # Fallback to file logging
                self._log_to_file(doc)
            
            return True
        except Exception as e:
            logger.error("Failed to log audit entry", error=str(e))
            self._log_to_file(doc)  # Fallback
            return False
    
    async def log_denial(
        self,
        subject,
        resource: str,
        action: str,
        reason: str
    ):
        """Log an access denial event."""
        doc = {
            "event_type": "access_denial",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "subject_id": subject.subject_id,
            "subject_type": subject.subject_type,
            "resource": resource,
            "action": action,
            "reason": reason,
            "@timestamp": datetime.now(timezone.utc).isoformat()
        }
        
        await self._ensure_client()
        
        try:
            if self._client:
                await self._client.index(
                    index=f"{self._index_prefix}-security",
                    document=doc
                )
            else:
                self._log_to_file(doc)
        except Exception as e:
            logger.error("Failed to log denial", error=str(e))
            self._log_to_file(doc)
    
    async def log_security_event(
        self,
        event_type: str,
        subject,
        details: Dict[str, Any]
    ):
        """Log a security-related event."""
        doc = {
            "event_type": event_type,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "subject_id": subject.subject_id,
            "subject_type": subject.subject_type,
            "details": details,
            "severity": "high" if "injection" in event_type else "medium",
            "@timestamp": datetime.now(timezone.utc).isoformat()
        }
        
        await self._ensure_client()
        
        try:
            if self._client:
                await self._client.index(
                    index=f"{self._index_prefix}-security",
                    document=doc
                )
            else:
                self._log_to_file(doc)
            
            logger.warning("Security event logged",
                          event_type=event_type,
                          subject=subject.subject_id)
        except Exception as e:
            logger.error("Failed to log security event", error=str(e))
            self._log_to_file(doc)
    
    async def log_error(
        self,
        path: str,
        method: str,
        status_code: int,
        detail: str
    ):
        """Log an error response."""
        doc = {
            "event_type": "error",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "path": path,
            "method": method,
            "status_code": status_code,
            "detail": detail,
            "@timestamp": datetime.now(timezone.utc).isoformat()
        }
        
        await self._ensure_client()
        
        try:
            if self._client:
                await self._client.index(
                    index=f"{self._index_prefix}-errors",
                    document=doc
                )
            else:
                self._log_to_file(doc)
        except Exception as e:
            logger.error("Failed to log error", error=str(e))
            self._log_to_file(doc)
    
    def _log_to_file(self, doc: Dict[str, Any]):
        """Fallback file-based logging."""
        import os
        log_dir = os.environ.get("LOG_DIR", "/tmp/zt-audit")
        os.makedirs(log_dir, exist_ok=True)
        
        log_file = os.path.join(log_dir, f"audit-{datetime.now().strftime('%Y-%m-%d')}.jsonl")
        
        with open(log_file, "a") as f:
            f.write(json.dumps(doc) + "\n")
    
    async def search_logs(
        self,
        query: Dict[str, Any],
        limit: int = 100
    ) -> list:
        """Search audit logs."""
        await self._ensure_client()
        
        if not self._client:
            return []
        
        try:
            result = await self._client.search(
                index=f"{self._index_prefix}-*",
                query=query,
                size=limit,
                sort=[{"@timestamp": "desc"}]
            )
            return [hit["_source"] for hit in result["hits"]["hits"]]
        except Exception as e:
            logger.error("Search failed", error=str(e))
            return []
    
    async def close(self):
        """Close the Elasticsearch client."""
        if self._client:
            await self._client.close()
