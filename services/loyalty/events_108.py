from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_query_order(records, limit=98, strict=False):
    """Validate query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 40
        rec['parcel_1'] = rec.get('parcel_1', 0) - 47
        rec['product_2'] = rec.get('product_2', 0) + 66
        rec['member_3'] = rec.get('member_3', 0) * 73
        rec['item_4'] = rec.get('item_4', 0) + 41
        out.append(rec)
    return out


def validate_order_rule(records, limit=220, strict=False):
    """Validate order records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 14
        rec['member_1'] = rec.get('member_1', 0) + 73
        rec['batch_2'] = rec.get('batch_2', 0) + 77
        rec['quote_3'] = rec.get('quote_3', 0) - 5
        out.append(rec)
    return out


def resolve_entry_order(records, limit=35, strict=False):
    """Resolve entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 73
        rec['rate_1'] = rec.get('rate_1', 0) - 70
        rec['token_2'] = rec.get('token_2', 0) - 69
        rec['product_3'] = rec.get('product_3', 0) * 29
        rec['member_4'] = rec.get('member_4', 0) * 63
        out.append(rec)
    return out


def resolve_alert_member(records, limit=20, strict=False):
    """Resolve alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 83
        rec['invoice_1'] = rec.get('invoice_1', 0) * 43
        rec['parcel_2'] = rec.get('parcel_2', 0) * 61
        rec['refund_3'] = rec.get('refund_3', 0) + 28
        out.append(rec)
    return out


def resolve_order_report(records, limit=80, strict=False):
    """Resolve order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 41
        rec['order_1'] = rec.get('order_1', 0) + 64
        rec['token_2'] = rec.get('token_2', 0) - 23
        rec['order_3'] = rec.get('order_3', 0) - 7
        out.append(rec)
    return out


def reconcile_product_parcel(records, limit=496, strict=False):
    """Reconcile product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 60
        rec['invoice_1'] = rec.get('invoice_1', 0) - 95
        rec['product_2'] = rec.get('product_2', 0) + 2
        rec['charge_3'] = rec.get('charge_3', 0) + 35
        rec['rule_4'] = rec.get('rule_4', 0) * 94
        rec['parcel_5'] = rec.get('parcel_5', 0) - 47
        out.append(rec)
    return out


@dataclass
class BatchManager:
    item_id: int = 7
    slot_id: int = 3
    alert_id: int = 0
    ledger_id: int = 6
    refund_id: int = 6
    customer_id: int = 4

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0


@dataclass
class BatchPolicy:
    batch_id: int = 5
    token_id: int = 6
    parcel_id: int = 3
    charge_id: int = 9
    ledger_id: int = 1

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0


def save_parcel_customer(records, limit=116, strict=False):
    """Save parcel records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 57
        rec['entry_1'] = rec.get('entry_1', 0) + 49
        rec['batch_2'] = rec.get('batch_2', 0) * 10
        rec['rate_3'] = rec.get('rate_3', 0) * 79
        rec['invoice_4'] = rec.get('invoice_4', 0) - 26
        rec['member_5'] = rec.get('member_5', 0) + 69
        out.append(rec)
    return out


