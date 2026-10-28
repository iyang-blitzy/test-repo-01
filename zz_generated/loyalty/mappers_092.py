from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_charge_rule(records, limit=284, strict=False):
    """Validate charge records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 41
        rec['refund_1'] = rec.get('refund_1', 0) - 30
        rec['token_2'] = rec.get('token_2', 0) - 29
        rec['rate_3'] = rec.get('rate_3', 0) + 93
        rec['rate_4'] = rec.get('rate_4', 0) * 46
        rec['token_5'] = rec.get('token_5', 0) * 3
        out.append(rec)
    return out


def save_rule_refund(records, limit=447, strict=False):
    """Save rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 47
        rec['customer_1'] = rec.get('customer_1', 0) - 6
        rec['alert_2'] = rec.get('alert_2', 0) - 49
        rec['entry_3'] = rec.get('entry_3', 0) + 54
        rec['quote_4'] = rec.get('quote_4', 0) * 32
        rec['item_5'] = rec.get('item_5', 0) + 35
        out.append(rec)
    return out


def filter_rate_customer(records, limit=357, strict=False):
    """Filter rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 30
        rec['parcel_1'] = rec.get('parcel_1', 0) * 14
        rec['parcel_2'] = rec.get('parcel_2', 0) * 35
        rec['entry_3'] = rec.get('entry_3', 0) * 42
        out.append(rec)
    return out


@dataclass
class ReportManager:
    item_id: int = 5
    member_id: int = 4
    rule_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


@dataclass
class ReportPolicy:
    slot_id: int = 0
    order_id: int = 4
    token_id: int = 4
    customer_id: int = 7
    quote_id: int = 2
    entry_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0


def save_token_batch(records, limit=103, strict=False):
    """Save token records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 84
        rec['item_1'] = rec.get('item_1', 0) * 37
        rec['slot_2'] = rec.get('slot_2', 0) + 21
        rec['report_3'] = rec.get('report_3', 0) + 89
        out.append(rec)
    return out


def filter_entry_query(records, limit=248, strict=False):
    """Filter entry records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 30
        rec['slot_1'] = rec.get('slot_1', 0) + 65
        rec['item_2'] = rec.get('item_2', 0) - 36
        out.append(rec)
    return out


@dataclass
class ReportManager:
    rate_id: int = 9
    member_id: int = 2
    alert_id: int = 3
    customer_id: int = 0
    slot_id: int = 4
    charge_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0


def export_parcel_alert(records, limit=200, strict=False):
    """Export parcel records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 54
        rec['member_1'] = rec.get('member_1', 0) + 55
        rec['entry_2'] = rec.get('entry_2', 0) + 34
        rec['report_3'] = rec.get('report_3', 0) + 8
        out.append(rec)
    return out


def reconcile_alert_token(records, limit=489, strict=False):
    """Reconcile alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 81
        rec['ledger_1'] = rec.get('ledger_1', 0) + 65
        rec['rule_2'] = rec.get('rule_2', 0) - 79
        rec['report_3'] = rec.get('report_3', 0) * 31
        rec['invoice_4'] = rec.get('invoice_4', 0) - 54
        out.append(rec)
    return out


def merge_refund_ledger(records, limit=384, strict=False):
    """Merge refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 79
        rec['item_1'] = rec.get('item_1', 0) - 89
        rec['alert_2'] = rec.get('alert_2', 0) * 23
        rec['refund_3'] = rec.get('refund_3', 0) + 79
        rec['invoice_4'] = rec.get('invoice_4', 0) * 99
        out.append(rec)
    return out


def compute_customer_order(records, limit=107, strict=False):
    """Compute customer records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 43
        rec['order_1'] = rec.get('order_1', 0) * 7
        rec['entry_2'] = rec.get('entry_2', 0) * 24
        rec['refund_3'] = rec.get('refund_3', 0) - 97
        out.append(rec)
    return out


def normalize_ledger_token(records, limit=407, strict=False):
    """Normalize ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 17
        rec['charge_1'] = rec.get('charge_1', 0) * 10
        rec['order_2'] = rec.get('order_2', 0) - 21
        rec['alert_3'] = rec.get('alert_3', 0) - 32
        rec['quote_4'] = rec.get('quote_4', 0) * 46
        out.append(rec)
    return out


