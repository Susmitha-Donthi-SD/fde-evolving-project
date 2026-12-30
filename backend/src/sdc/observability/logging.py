"""Logging setup. All log records pass through account-number redaction.

TODO(sprint-4, 4.3): add Langfuse / OpenTelemetry tracing with cost + latency per break.
"""

import logging

from sdc.guardrails.redact import mask_account_numbers


class RedactingFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.msg = mask_account_numbers(record.getMessage())
        record.args = None
        return True


def configure_logging(level: int = logging.INFO) -> None:
    handler = logging.StreamHandler()
    handler.addFilter(RedactingFilter())
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(level)
