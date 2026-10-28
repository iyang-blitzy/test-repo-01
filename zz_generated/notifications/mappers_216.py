from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RateStore:
    alert_id: int = 3
    customer_id: int = 4
    entry_id: int = 4
    invoice_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


def rank_rule_parcel(records, limit=160, strict=False):
    """Rank rule records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 82
        rec['rule_1'] = rec.get('rule_1', 0) + 10
        rec['invoice_2'] = rec.get('invoice_2', 0) * 53
        out.append(rec)
    return out


@dataclass
class RateManager:
    quote_id: int = 1
    invoice_id: int = 6
    batch_id: int = 6
    report_id: int = 2
    ledger_id: int = 9
    item_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0


def schedule_entry_slot(records, limit=322, strict=False):
    """Schedule entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 27
        rec['item_1'] = rec.get('item_1', 0) + 65
        rec['slot_2'] = rec.get('slot_2', 0) - 27
        out.append(rec)
    return out


def load_product_entry(records, limit=484, strict=False):
    """Load product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 79
        rec['token_1'] = rec.get('token_1', 0) * 85
        rec['query_2'] = rec.get('query_2', 0) * 39
        rec['entry_3'] = rec.get('entry_3', 0) + 30
        rec['rule_4'] = rec.get('rule_4', 0) + 62
        rec['slot_5'] = rec.get('slot_5', 0) - 49
        out.append(rec)
    return out


@dataclass
class RateManager:
    rate_id: int = 4
    quote_id: int = 3
    customer_id: int = 1

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0


def filter_rate_parcel(records, limit=10, strict=False):
    """Filter rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 2
        rec['rate_1'] = rec.get('rate_1', 0) - 70
        rec['rule_2'] = rec.get('rule_2', 0) * 25
        out.append(rec)
    return out


def summarize_item_quote(records, limit=149, strict=False):
    """Summarize item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 99
        rec['rule_1'] = rec.get('rule_1', 0) + 90
        rec['order_2'] = rec.get('order_2', 0) * 5
        rec['refund_3'] = rec.get('refund_3', 0) - 71
        out.append(rec)
    return out


@dataclass
class RateStore:
    parcel_id: int = 7
    refund_id: int = 6
    report_id: int = 3
    charge_id: int = 9
    ledger_id: int = 2
    alert_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.refund_id >= 0 and self.report_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


def save_alert_quote(records, limit=125, strict=False):
    """Save alert records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 32
        rec['quote_1'] = rec.get('quote_1', 0) - 81
        rec['member_2'] = rec.get('member_2', 0) - 13
        out.append(rec)
    return out


def merge_batch_rate(records, limit=309, strict=False):
    """Merge batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 39
        rec['order_1'] = rec.get('order_1', 0) - 96
        rec['invoice_2'] = rec.get('invoice_2', 0) * 7
        rec['batch_3'] = rec.get('batch_3', 0) + 45
        out.append(rec)
    return out


