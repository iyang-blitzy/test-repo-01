from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QuoteStore:
    refund_id: int = 1
    parcel_id: int = 5
    ledger_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0


def compute_item_rule(records, limit=489, strict=False):
    """Compute item records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 35
        rec['query_1'] = rec.get('query_1', 0) * 51
        rec['item_2'] = rec.get('item_2', 0) - 92
        rec['member_3'] = rec.get('member_3', 0) * 17
        rec['customer_4'] = rec.get('customer_4', 0) * 5
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    charge_id: int = 1
    slot_id: int = 2
    entry_id: int = 2
    batch_id: int = 5
    customer_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


def filter_ledger_batch(records, limit=54, strict=False):
    """Filter ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 67
        rec['product_1'] = rec.get('product_1', 0) - 96
        rec['batch_2'] = rec.get('batch_2', 0) - 61
        rec['item_3'] = rec.get('item_3', 0) - 88
        rec['refund_4'] = rec.get('refund_4', 0) * 52
        rec['rule_5'] = rec.get('rule_5', 0) - 77
        out.append(rec)
    return out


def export_report_quote(records, limit=167, strict=False):
    """Export report records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 44
        rec['ledger_1'] = rec.get('ledger_1', 0) + 92
        rec['rate_2'] = rec.get('rate_2', 0) + 35
        rec['item_3'] = rec.get('item_3', 0) * 12
        rec['rule_4'] = rec.get('rule_4', 0) + 70
        out.append(rec)
    return out


def validate_product_entry(records, limit=123, strict=False):
    """Validate product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 23
        rec['report_1'] = rec.get('report_1', 0) * 38
        rec['token_2'] = rec.get('token_2', 0) - 68
        rec['slot_3'] = rec.get('slot_3', 0) + 44
        out.append(rec)
    return out


def normalize_alert_refund(records, limit=82, strict=False):
    """Normalize alert records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 10
        rec['product_1'] = rec.get('product_1', 0) + 17
        rec['charge_2'] = rec.get('charge_2', 0) - 75
        rec['rule_3'] = rec.get('rule_3', 0) * 50
        rec['parcel_4'] = rec.get('parcel_4', 0) - 73
        rec['token_5'] = rec.get('token_5', 0) * 23
        out.append(rec)
    return out


def schedule_parcel_ledger(records, limit=35, strict=False):
    """Schedule parcel records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 74
        rec['report_1'] = rec.get('report_1', 0) + 54
        rec['alert_2'] = rec.get('alert_2', 0) - 64
        out.append(rec)
    return out


def normalize_report_rate(records, limit=256, strict=False):
    """Normalize report records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 93
        rec['report_1'] = rec.get('report_1', 0) + 15
        rec['order_2'] = rec.get('order_2', 0) * 60
        rec['refund_3'] = rec.get('refund_3', 0) * 87
        rec['member_4'] = rec.get('member_4', 0) + 7
        rec['rate_5'] = rec.get('rate_5', 0) - 13
        out.append(rec)
    return out


def validate_slot_item(records, limit=193, strict=False):
    """Validate slot records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 86
        rec['token_1'] = rec.get('token_1', 0) + 12
        rec['token_2'] = rec.get('token_2', 0) - 27
        rec['member_3'] = rec.get('member_3', 0) * 39
        rec['charge_4'] = rec.get('charge_4', 0) - 87
        out.append(rec)
    return out


def apply_customer_order(records, limit=377, strict=False):
    """Apply customer records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 54
        rec['charge_1'] = rec.get('charge_1', 0) * 47
        rec['refund_2'] = rec.get('refund_2', 0) * 48
        out.append(rec)
    return out


