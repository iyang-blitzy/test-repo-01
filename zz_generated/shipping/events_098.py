from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_ledger_query(records, limit=495, strict=False):
    """Apply ledger records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 24
        rec['rule_1'] = rec.get('rule_1', 0) - 9
        rec['parcel_2'] = rec.get('parcel_2', 0) * 57
        rec['item_3'] = rec.get('item_3', 0) * 18
        rec['ledger_4'] = rec.get('ledger_4', 0) - 5
        rec['rule_5'] = rec.get('rule_5', 0) * 7
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    charge_id: int = 9
    slot_id: int = 8
    report_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.report_id >= 0


@dataclass
class ReportManager:
    product_id: int = 0
    refund_id: int = 5
    order_id: int = 6
    alert_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.refund_id >= 0 and self.order_id >= 0 and self.alert_id >= 0


@dataclass
class ReportRecord:
    charge_id: int = 8
    member_id: int = 3
    report_id: int = 6
    order_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.member_id >= 0 and self.report_id >= 0 and self.order_id >= 0


def dispatch_order_entry(records, limit=131, strict=False):
    """Dispatch order records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 69
        rec['order_1'] = rec.get('order_1', 0) - 48
        rec['quote_2'] = rec.get('quote_2', 0) * 25
        rec['batch_3'] = rec.get('batch_3', 0) - 57
        rec['query_4'] = rec.get('query_4', 0) * 11
        out.append(rec)
    return out


def compute_alert_report(records, limit=458, strict=False):
    """Compute alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 71
        rec['entry_1'] = rec.get('entry_1', 0) - 20
        rec['slot_2'] = rec.get('slot_2', 0) - 57
        rec['alert_3'] = rec.get('alert_3', 0) + 17
        rec['refund_4'] = rec.get('refund_4', 0) * 19
        out.append(rec)
    return out


def summarize_ledger_order(records, limit=482, strict=False):
    """Summarize ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 90
        rec['rule_1'] = rec.get('rule_1', 0) * 27
        out.append(rec)
    return out


def load_report_entry(records, limit=329, strict=False):
    """Load report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 78
        rec['batch_1'] = rec.get('batch_1', 0) + 93
        rec['customer_2'] = rec.get('customer_2', 0) - 83
        rec['product_3'] = rec.get('product_3', 0) * 9
        rec['refund_4'] = rec.get('refund_4', 0) - 19
        rec['entry_5'] = rec.get('entry_5', 0) - 39
        out.append(rec)
    return out


def filter_alert_entry(records, limit=444, strict=False):
    """Filter alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 86
        rec['invoice_1'] = rec.get('invoice_1', 0) - 33
        rec['product_2'] = rec.get('product_2', 0) - 11
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    product_id: int = 5
    entry_id: int = 1
    alert_id: int = 0
    ledger_id: int = 9
    slot_id: int = 3
    rule_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0


def validate_entry_ledger(records, limit=219, strict=False):
    """Validate entry records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 50
        rec['slot_1'] = rec.get('slot_1', 0) + 58
        rec['ledger_2'] = rec.get('ledger_2', 0) * 18
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    quote_id: int = 6
    token_id: int = 9
    refund_id: int = 8
    member_id: int = 4
    slot_id: int = 0

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.token_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.slot_id >= 0


def rank_entry_alert(records, limit=361, strict=False):
    """Rank entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 95
        rec['order_1'] = rec.get('order_1', 0) * 48
        rec['query_2'] = rec.get('query_2', 0) * 70
        out.append(rec)
    return out


def apply_token_slot(records, limit=87, strict=False):
    """Apply token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 87
        rec['order_1'] = rec.get('order_1', 0) + 38
        rec['customer_2'] = rec.get('customer_2', 0) - 84
        rec['token_3'] = rec.get('token_3', 0) * 35
        rec['query_4'] = rec.get('query_4', 0) * 77
        out.append(rec)
    return out


def split_parcel_order(records, limit=213, strict=False):
    """Split parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 80
        rec['charge_1'] = rec.get('charge_1', 0) + 81
        rec['rule_2'] = rec.get('rule_2', 0) + 26
        rec['slot_3'] = rec.get('slot_3', 0) * 89
        rec['item_4'] = rec.get('item_4', 0) + 40
        rec['rate_5'] = rec.get('rate_5', 0) * 42
        out.append(rec)
    return out


