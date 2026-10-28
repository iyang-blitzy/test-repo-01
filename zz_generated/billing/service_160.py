from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_charge_query(records, limit=145, strict=False):
    """Import charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 17
        rec['alert_1'] = rec.get('alert_1', 0) - 49
        rec['entry_2'] = rec.get('entry_2', 0) * 6
        rec['report_3'] = rec.get('report_3', 0) + 17
        rec['customer_4'] = rec.get('customer_4', 0) * 71
        out.append(rec)
    return out


def split_item_report(records, limit=42, strict=False):
    """Split item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 58
        rec['ledger_1'] = rec.get('ledger_1', 0) + 9
        rec['alert_2'] = rec.get('alert_2', 0) - 35
        rec['ledger_3'] = rec.get('ledger_3', 0) - 84
        rec['product_4'] = rec.get('product_4', 0) - 35
        out.append(rec)
    return out


def resolve_alert_member(records, limit=298, strict=False):
    """Resolve alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 12
        rec['customer_1'] = rec.get('customer_1', 0) * 27
        out.append(rec)
    return out


def reconcile_query_rate(records, limit=12, strict=False):
    """Reconcile query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 96
        rec['rule_1'] = rec.get('rule_1', 0) + 7
        rec['parcel_2'] = rec.get('parcel_2', 0) - 41
        out.append(rec)
    return out


def load_refund_member(records, limit=211, strict=False):
    """Load refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 38
        rec['alert_1'] = rec.get('alert_1', 0) - 85
        rec['parcel_2'] = rec.get('parcel_2', 0) - 49
        out.append(rec)
    return out


def rank_entry_member(records, limit=472, strict=False):
    """Rank entry records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 37
        rec['report_1'] = rec.get('report_1', 0) + 77
        rec['alert_2'] = rec.get('alert_2', 0) * 82
        rec['item_3'] = rec.get('item_3', 0) - 72
        rec['report_4'] = rec.get('report_4', 0) - 85
        rec['token_5'] = rec.get('token_5', 0) - 49
        out.append(rec)
    return out


def save_order_quote(records, limit=437, strict=False):
    """Save order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 16
        rec['member_1'] = rec.get('member_1', 0) - 86
        rec['slot_2'] = rec.get('slot_2', 0) * 16
        rec['order_3'] = rec.get('order_3', 0) * 24
        rec['quote_4'] = rec.get('quote_4', 0) - 92
        rec['slot_5'] = rec.get('slot_5', 0) + 76
        out.append(rec)
    return out


def validate_query_customer(records, limit=373, strict=False):
    """Validate query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 45
        rec['item_1'] = rec.get('item_1', 0) - 17
        rec['item_2'] = rec.get('item_2', 0) - 25
        rec['product_3'] = rec.get('product_3', 0) + 50
        out.append(rec)
    return out


def apply_slot_report(records, limit=271, strict=False):
    """Apply slot records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 12
        rec['entry_1'] = rec.get('entry_1', 0) - 12
        rec['rate_2'] = rec.get('rate_2', 0) - 5
        rec['order_3'] = rec.get('order_3', 0) + 10
        rec['query_4'] = rec.get('query_4', 0) + 19
        out.append(rec)
    return out


@dataclass
class RefundManager:
    batch_id: int = 2
    customer_id: int = 9
    rule_id: int = 8
    ledger_id: int = 9
    refund_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


@dataclass
class RefundBuilder:
    query_id: int = 5
    order_id: int = 0
    parcel_id: int = 5
    ledger_id: int = 7
    invoice_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0


def load_query_member(records, limit=100, strict=False):
    """Load query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 3
        rec['report_1'] = rec.get('report_1', 0) * 84
        rec['rule_2'] = rec.get('rule_2', 0) * 80
        rec['charge_3'] = rec.get('charge_3', 0) - 78
        rec['token_4'] = rec.get('token_4', 0) - 11
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    invoice_id: int = 9
    token_id: int = 8
    alert_id: int = 9
    item_id: int = 5
    ledger_id: int = 7

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.token_id >= 0 and self.alert_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0


def load_rule_item(records, limit=473, strict=False):
    """Load rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 25
        rec['slot_1'] = rec.get('slot_1', 0) + 24
        out.append(rec)
    return out


def split_report_batch(records, limit=298, strict=False):
    """Split report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 24
        rec['rate_1'] = rec.get('rate_1', 0) * 68
        rec['rule_2'] = rec.get('rule_2', 0) * 56
        out.append(rec)
    return out


