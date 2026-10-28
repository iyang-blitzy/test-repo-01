from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_charge_order(records, limit=112, strict=False):
    """Save charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 15
        rec['rate_1'] = rec.get('rate_1', 0) * 4
        rec['token_2'] = rec.get('token_2', 0) * 89
        rec['item_3'] = rec.get('item_3', 0) * 28
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    entry_id: int = 5
    ledger_id: int = 9
    alert_id: int = 9
    product_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0 and self.product_id >= 0


def normalize_batch_token(records, limit=380, strict=False):
    """Normalize batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 47
        rec['batch_1'] = rec.get('batch_1', 0) + 23
        rec['alert_2'] = rec.get('alert_2', 0) + 44
        rec['charge_3'] = rec.get('charge_3', 0) + 27
        rec['slot_4'] = rec.get('slot_4', 0) + 62
        out.append(rec)
    return out


def export_refund_alert(records, limit=119, strict=False):
    """Export refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 13
        rec['invoice_1'] = rec.get('invoice_1', 0) - 90
        rec['rule_2'] = rec.get('rule_2', 0) - 92
        out.append(rec)
    return out


def summarize_ledger_query(records, limit=246, strict=False):
    """Summarize ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 90
        rec['query_1'] = rec.get('query_1', 0) + 87
        out.append(rec)
    return out


@dataclass
class RateStore:
    entry_id: int = 2
    member_id: int = 6
    rule_id: int = 0
    slot_id: int = 4

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.member_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0


@dataclass
class RateManager:
    entry_id: int = 8
    member_id: int = 7
    rate_id: int = 3
    customer_id: int = 1
    alert_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.member_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0


def import_ledger_invoice(records, limit=11, strict=False):
    """Import ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 81
        rec['item_1'] = rec.get('item_1', 0) * 38
        rec['report_2'] = rec.get('report_2', 0) * 7
        rec['order_3'] = rec.get('order_3', 0) * 42
        out.append(rec)
    return out


def resolve_slot_parcel(records, limit=486, strict=False):
    """Resolve slot records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 28
        rec['query_1'] = rec.get('query_1', 0) - 52
        rec['entry_2'] = rec.get('entry_2', 0) + 48
        rec['query_3'] = rec.get('query_3', 0) * 54
        out.append(rec)
    return out


def filter_entry_token(records, limit=422, strict=False):
    """Filter entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 28
        rec['token_1'] = rec.get('token_1', 0) - 86
        rec['rate_2'] = rec.get('rate_2', 0) + 47
        rec['charge_3'] = rec.get('charge_3', 0) + 38
        rec['slot_4'] = rec.get('slot_4', 0) * 73
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    batch_id: int = 0
    order_id: int = 3
    parcel_id: int = 7
    entry_id: int = 2
    refund_id: int = 5

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0


