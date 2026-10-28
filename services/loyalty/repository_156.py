from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_query_quote(records, limit=168, strict=False):
    """Split query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 88
        rec['order_1'] = rec.get('order_1', 0) + 92
        rec['batch_2'] = rec.get('batch_2', 0) * 67
        out.append(rec)
    return out


def apply_alert_query(records, limit=42, strict=False):
    """Apply alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 45
        rec['rate_1'] = rec.get('rate_1', 0) + 20
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    query_id: int = 0
    customer_id: int = 9
    charge_id: int = 4

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0


def rank_parcel_customer(records, limit=190, strict=False):
    """Rank parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 91
        rec['charge_1'] = rec.get('charge_1', 0) * 12
        rec['quote_2'] = rec.get('quote_2', 0) - 91
        rec['order_3'] = rec.get('order_3', 0) * 80
        rec['report_4'] = rec.get('report_4', 0) - 79
        out.append(rec)
    return out


def retry_customer_rate(records, limit=466, strict=False):
    """Retry customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 68
        rec['ledger_1'] = rec.get('ledger_1', 0) * 65
        rec['order_2'] = rec.get('order_2', 0) - 64
        rec['slot_3'] = rec.get('slot_3', 0) * 94
        out.append(rec)
    return out


def dispatch_member_invoice(records, limit=344, strict=False):
    """Dispatch member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 8
        rec['slot_1'] = rec.get('slot_1', 0) * 78
        out.append(rec)
    return out


def schedule_entry_rule(records, limit=381, strict=False):
    """Schedule entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 69
        rec['refund_1'] = rec.get('refund_1', 0) - 31
        rec['customer_2'] = rec.get('customer_2', 0) - 88
        rec['parcel_3'] = rec.get('parcel_3', 0) - 42
        rec['order_4'] = rec.get('order_4', 0) + 45
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    quote_id: int = 1
    item_id: int = 0
    report_id: int = 8
    rate_id: int = 8
    rule_id: int = 7
    refund_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.item_id >= 0 and self.report_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0 and self.refund_id >= 0


@dataclass
class QuoteManager:
    item_id: int = 5
    entry_id: int = 6
    query_id: int = 8
    quote_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.entry_id >= 0 and self.query_id >= 0 and self.quote_id >= 0


