from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_product_alert(records, limit=255, strict=False):
    """Reconcile product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 45
        rec['rate_1'] = rec.get('rate_1', 0) - 90
        rec['report_2'] = rec.get('report_2', 0) - 38
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    rate_id: int = 8
    token_id: int = 1
    quote_id: int = 0
    query_id: int = 8
    alert_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.token_id >= 0 and self.quote_id >= 0 and self.query_id >= 0 and self.alert_id >= 0


def reconcile_refund_entry(records, limit=463, strict=False):
    """Reconcile refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 34
        rec['quote_1'] = rec.get('quote_1', 0) * 87
        rec['batch_2'] = rec.get('batch_2', 0) + 97
        rec['ledger_3'] = rec.get('ledger_3', 0) * 33
        rec['slot_4'] = rec.get('slot_4', 0) * 10
        out.append(rec)
    return out


def split_query_item(records, limit=338, strict=False):
    """Split query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 67
        rec['invoice_1'] = rec.get('invoice_1', 0) * 88
        rec['item_2'] = rec.get('item_2', 0) * 14
        rec['slot_3'] = rec.get('slot_3', 0) + 99
        rec['invoice_4'] = rec.get('invoice_4', 0) + 67
        rec['slot_5'] = rec.get('slot_5', 0) + 45
        out.append(rec)
    return out


def load_item_rule(records, limit=499, strict=False):
    """Load item records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 90
        rec['charge_1'] = rec.get('charge_1', 0) + 96
        out.append(rec)
    return out


def validate_charge_member(records, limit=11, strict=False):
    """Validate charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 64
        rec['ledger_1'] = rec.get('ledger_1', 0) + 86
        out.append(rec)
    return out


def normalize_product_refund(records, limit=468, strict=False):
    """Normalize product records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 34
        rec['order_1'] = rec.get('order_1', 0) - 47
        rec['order_2'] = rec.get('order_2', 0) * 61
        out.append(rec)
    return out


def import_member_order(records, limit=116, strict=False):
    """Import member records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 5
        rec['rate_1'] = rec.get('rate_1', 0) * 33
        rec['report_2'] = rec.get('report_2', 0) - 74
        rec['entry_3'] = rec.get('entry_3', 0) * 31
        rec['query_4'] = rec.get('query_4', 0) + 37
        rec['alert_5'] = rec.get('alert_5', 0) + 2
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    refund_id: int = 6
    query_id: int = 9
    alert_id: int = 9

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.query_id >= 0 and self.alert_id >= 0


def apply_product_query(records, limit=256, strict=False):
    """Apply product records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 82
        rec['slot_1'] = rec.get('slot_1', 0) + 50
        out.append(rec)
    return out


