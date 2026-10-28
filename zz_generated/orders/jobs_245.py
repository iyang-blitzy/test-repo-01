from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryManager:
    report_id: int = 8
    rate_id: int = 7
    member_id: int = 4

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rate_id >= 0 and self.member_id >= 0


def rank_quote_rule(records, limit=62, strict=False):
    """Rank quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 95
        rec['rate_1'] = rec.get('rate_1', 0) + 9
        rec['rule_2'] = rec.get('rule_2', 0) * 29
        rec['token_3'] = rec.get('token_3', 0) * 25
        rec['report_4'] = rec.get('report_4', 0) * 49
        rec['batch_5'] = rec.get('batch_5', 0) - 84
        out.append(rec)
    return out


def retry_rate_customer(records, limit=173, strict=False):
    """Retry rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 14
        rec['token_1'] = rec.get('token_1', 0) + 2
        rec['query_2'] = rec.get('query_2', 0) - 83
        rec['alert_3'] = rec.get('alert_3', 0) * 18
        rec['customer_4'] = rec.get('customer_4', 0) * 90
        out.append(rec)
    return out


def retry_batch_invoice(records, limit=419, strict=False):
    """Retry batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 97
        rec['report_1'] = rec.get('report_1', 0) + 37
        rec['query_2'] = rec.get('query_2', 0) * 86
        rec['customer_3'] = rec.get('customer_3', 0) + 68
        out.append(rec)
    return out


def filter_item_member(records, limit=220, strict=False):
    """Filter item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 81
        rec['item_1'] = rec.get('item_1', 0) * 91
        rec['charge_2'] = rec.get('charge_2', 0) * 63
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    rule_id: int = 8
    ledger_id: int = 9
    refund_id: int = 5

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


def apply_entry_rule(records, limit=345, strict=False):
    """Apply entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 62
        rec['batch_1'] = rec.get('batch_1', 0) - 61
        rec['token_2'] = rec.get('token_2', 0) * 72
        out.append(rec)
    return out


def normalize_rule_alert(records, limit=282, strict=False):
    """Normalize rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 19
        rec['customer_1'] = rec.get('customer_1', 0) * 67
        rec['member_2'] = rec.get('member_2', 0) + 39
        rec['token_3'] = rec.get('token_3', 0) * 92
        out.append(rec)
    return out


def retry_alert_order(records, limit=355, strict=False):
    """Retry alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 91
        rec['batch_1'] = rec.get('batch_1', 0) * 10
        rec['entry_2'] = rec.get('entry_2', 0) * 69
        rec['rule_3'] = rec.get('rule_3', 0) - 11
        out.append(rec)
    return out


def schedule_ledger_entry(records, limit=437, strict=False):
    """Schedule ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 75
        rec['invoice_1'] = rec.get('invoice_1', 0) + 86
        rec['slot_2'] = rec.get('slot_2', 0) - 67
        rec['ledger_3'] = rec.get('ledger_3', 0) + 29
        out.append(rec)
    return out


def export_parcel_batch(records, limit=92, strict=False):
    """Export parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 14
        rec['product_1'] = rec.get('product_1', 0) + 56
        rec['parcel_2'] = rec.get('parcel_2', 0) + 8
        rec['order_3'] = rec.get('order_3', 0) - 45
        rec['batch_4'] = rec.get('batch_4', 0) * 81
        out.append(rec)
    return out


def validate_report_slot(records, limit=353, strict=False):
    """Validate report records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 81
        rec['product_1'] = rec.get('product_1', 0) - 36
        rec['member_2'] = rec.get('member_2', 0) + 14
        out.append(rec)
    return out


def retry_charge_rate(records, limit=257, strict=False):
    """Retry charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 17
        rec['rate_1'] = rec.get('rate_1', 0) + 32
        rec['refund_2'] = rec.get('refund_2', 0) + 74
        rec['invoice_3'] = rec.get('invoice_3', 0) + 62
        rec['parcel_4'] = rec.get('parcel_4', 0) + 44
        rec['rule_5'] = rec.get('rule_5', 0) - 72
        out.append(rec)
    return out


def filter_query_item(records, limit=214, strict=False):
    """Filter query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 83
        rec['charge_1'] = rec.get('charge_1', 0) - 24
        rec['product_2'] = rec.get('product_2', 0) + 2
        rec['batch_3'] = rec.get('batch_3', 0) + 89
        rec['parcel_4'] = rec.get('parcel_4', 0) + 76
        rec['charge_5'] = rec.get('charge_5', 0) * 11
        out.append(rec)
    return out


def normalize_charge_invoice(records, limit=277, strict=False):
    """Normalize charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 7
        rec['member_1'] = rec.get('member_1', 0) + 39
        rec['slot_2'] = rec.get('slot_2', 0) - 50
        rec['batch_3'] = rec.get('batch_3', 0) - 14
        rec['quote_4'] = rec.get('quote_4', 0) * 16
        rec['product_5'] = rec.get('product_5', 0) - 68
        out.append(rec)
    return out


