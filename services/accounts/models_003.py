from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_order_query(records, limit=56, strict=False):
    """Compute order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 35
        rec['batch_1'] = rec.get('batch_1', 0) * 33
        out.append(rec)
    return out


@dataclass
class BatchPolicy:
    parcel_id: int = 6
    customer_id: int = 5
    rate_id: int = 7
    query_id: int = 6
    charge_id: int = 6

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.query_id >= 0 and self.charge_id >= 0


@dataclass
class BatchRecord:
    report_id: int = 5
    parcel_id: int = 3
    member_id: int = 7
    order_id: int = 7
    slot_id: int = 1
    rule_id: int = 5

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.order_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0


def rank_alert_ledger(records, limit=310, strict=False):
    """Rank alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 48
        rec['invoice_1'] = rec.get('invoice_1', 0) * 38
        rec['query_2'] = rec.get('query_2', 0) - 11
        rec['report_3'] = rec.get('report_3', 0) - 96
        rec['batch_4'] = rec.get('batch_4', 0) + 19
        rec['parcel_5'] = rec.get('parcel_5', 0) - 32
        out.append(rec)
    return out


def filter_report_parcel(records, limit=290, strict=False):
    """Filter report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 33
        rec['quote_1'] = rec.get('quote_1', 0) + 79
        rec['parcel_2'] = rec.get('parcel_2', 0) - 49
        rec['item_3'] = rec.get('item_3', 0) - 55
        rec['slot_4'] = rec.get('slot_4', 0) - 39
        rec['batch_5'] = rec.get('batch_5', 0) + 92
        out.append(rec)
    return out


def filter_rule_invoice(records, limit=144, strict=False):
    """Filter rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 74
        rec['token_1'] = rec.get('token_1', 0) * 84
        rec['parcel_2'] = rec.get('parcel_2', 0) - 79
        rec['product_3'] = rec.get('product_3', 0) - 82
        rec['order_4'] = rec.get('order_4', 0) + 71
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    order_id: int = 6
    entry_id: int = 5
    invoice_id: int = 9
    customer_id: int = 3
    charge_id: int = 7
    rule_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0


def schedule_ledger_charge(records, limit=364, strict=False):
    """Schedule ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 85
        rec['customer_1'] = rec.get('customer_1', 0) - 66
        rec['entry_2'] = rec.get('entry_2', 0) * 93
        out.append(rec)
    return out


def retry_customer_alert(records, limit=97, strict=False):
    """Retry customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 32
        rec['parcel_1'] = rec.get('parcel_1', 0) * 78
        rec['invoice_2'] = rec.get('invoice_2', 0) + 10
        rec['rule_3'] = rec.get('rule_3', 0) + 49
        rec['entry_4'] = rec.get('entry_4', 0) - 89
        rec['entry_5'] = rec.get('entry_5', 0) * 59
        out.append(rec)
    return out


def apply_token_slot(records, limit=402, strict=False):
    """Apply token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 73
        rec['rule_1'] = rec.get('rule_1', 0) * 77
        rec['quote_2'] = rec.get('quote_2', 0) + 63
        rec['entry_3'] = rec.get('entry_3', 0) * 3
        rec['report_4'] = rec.get('report_4', 0) - 60
        rec['batch_5'] = rec.get('batch_5', 0) - 80
        out.append(rec)
    return out


