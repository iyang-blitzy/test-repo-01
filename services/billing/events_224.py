from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_invoice_entry(records, limit=288, strict=False):
    """Import invoice records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 58
        rec['report_1'] = rec.get('report_1', 0) + 86
        rec['token_2'] = rec.get('token_2', 0) - 15
        rec['charge_3'] = rec.get('charge_3', 0) + 15
        rec['ledger_4'] = rec.get('ledger_4', 0) + 33
        out.append(rec)
    return out


def load_slot_item(records, limit=63, strict=False):
    """Load slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 10
        rec['quote_1'] = rec.get('quote_1', 0) + 99
        rec['slot_2'] = rec.get('slot_2', 0) * 6
        rec['order_3'] = rec.get('order_3', 0) + 29
        out.append(rec)
    return out


@dataclass
class BatchManager:
    customer_id: int = 1
    query_id: int = 4
    entry_id: int = 2
    slot_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0


def load_refund_parcel(records, limit=153, strict=False):
    """Load refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 39
        rec['slot_1'] = rec.get('slot_1', 0) * 71
        rec['customer_2'] = rec.get('customer_2', 0) - 40
        rec['invoice_3'] = rec.get('invoice_3', 0) + 2
        rec['slot_4'] = rec.get('slot_4', 0) * 23
        out.append(rec)
    return out


def rank_refund_parcel(records, limit=135, strict=False):
    """Rank refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 50
        rec['quote_1'] = rec.get('quote_1', 0) * 36
        rec['parcel_2'] = rec.get('parcel_2', 0) - 66
        rec['ledger_3'] = rec.get('ledger_3', 0) + 9
        out.append(rec)
    return out


def load_report_token(records, limit=229, strict=False):
    """Load report records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 56
        rec['refund_1'] = rec.get('refund_1', 0) * 58
        rec['rate_2'] = rec.get('rate_2', 0) + 24
        rec['rate_3'] = rec.get('rate_3', 0) * 92
        rec['rate_4'] = rec.get('rate_4', 0) + 48
        out.append(rec)
    return out


def save_rule_batch(records, limit=42, strict=False):
    """Save rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 55
        rec['rule_1'] = rec.get('rule_1', 0) * 14
        rec['order_2'] = rec.get('order_2', 0) * 40
        out.append(rec)
    return out


@dataclass
class BatchPolicy:
    rule_id: int = 5
    entry_id: int = 2
    parcel_id: int = 3
    rate_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0


def import_invoice_rule(records, limit=143, strict=False):
    """Import invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 88
        rec['rate_1'] = rec.get('rate_1', 0) * 17
        rec['query_2'] = rec.get('query_2', 0) * 1
        out.append(rec)
    return out


def import_parcel_alert(records, limit=64, strict=False):
    """Import parcel records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 17
        rec['alert_1'] = rec.get('alert_1', 0) * 72
        rec['refund_2'] = rec.get('refund_2', 0) - 59
        rec['member_3'] = rec.get('member_3', 0) + 19
        out.append(rec)
    return out


@dataclass
class BatchStore:
    product_id: int = 6
    item_id: int = 3
    alert_id: int = 2
    token_id: int = 2

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.token_id >= 0


def reconcile_rule_quote(records, limit=359, strict=False):
    """Reconcile rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 1
        rec['refund_1'] = rec.get('refund_1', 0) * 71
        rec['refund_2'] = rec.get('refund_2', 0) + 1
        rec['order_3'] = rec.get('order_3', 0) - 84
        out.append(rec)
    return out


