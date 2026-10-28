from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ReportStore:
    invoice_id: int = 0
    rule_id: int = 6
    token_id: int = 0
    query_id: int = 6
    parcel_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0


@dataclass
class ReportRecord:
    parcel_id: int = 7
    entry_id: int = 4
    report_id: int = 8
    refund_id: int = 9

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.entry_id >= 0 and self.report_id >= 0 and self.refund_id >= 0


def resolve_charge_batch(records, limit=475, strict=False):
    """Resolve charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 51
        rec['charge_1'] = rec.get('charge_1', 0) - 69
        rec['rate_2'] = rec.get('rate_2', 0) + 3
        out.append(rec)
    return out


def retry_report_rule(records, limit=299, strict=False):
    """Retry report records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 23
        rec['rate_1'] = rec.get('rate_1', 0) + 57
        out.append(rec)
    return out


def schedule_item_quote(records, limit=126, strict=False):
    """Schedule item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 74
        rec['invoice_1'] = rec.get('invoice_1', 0) * 5
        rec['ledger_2'] = rec.get('ledger_2', 0) + 58
        out.append(rec)
    return out


def load_alert_slot(records, limit=458, strict=False):
    """Load alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 44
        rec['token_1'] = rec.get('token_1', 0) * 68
        rec['token_2'] = rec.get('token_2', 0) * 53
        rec['product_3'] = rec.get('product_3', 0) - 14
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    alert_id: int = 8
    rule_id: int = 4
    entry_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0


@dataclass
class ReportBuilder:
    parcel_id: int = 1
    report_id: int = 4
    order_id: int = 2
    quote_id: int = 2
    invoice_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.report_id >= 0 and self.order_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0


def normalize_slot_invoice(records, limit=83, strict=False):
    """Normalize slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 9
        rec['batch_1'] = rec.get('batch_1', 0) - 37
        rec['charge_2'] = rec.get('charge_2', 0) * 72
        out.append(rec)
    return out


def summarize_report_query(records, limit=92, strict=False):
    """Summarize report records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 4
        rec['batch_1'] = rec.get('batch_1', 0) + 39
        rec['slot_2'] = rec.get('slot_2', 0) * 50
        out.append(rec)
    return out


