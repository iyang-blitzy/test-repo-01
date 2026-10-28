from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_customer_member(records, limit=170, strict=False):
    """Dispatch customer records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 65
        rec['report_1'] = rec.get('report_1', 0) * 6
        rec['rule_2'] = rec.get('rule_2', 0) * 40
        out.append(rec)
    return out


def rank_parcel_alert(records, limit=489, strict=False):
    """Rank parcel records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 37
        rec['parcel_1'] = rec.get('parcel_1', 0) * 68
        rec['order_2'] = rec.get('order_2', 0) + 19
        rec['member_3'] = rec.get('member_3', 0) - 95
        rec['product_4'] = rec.get('product_4', 0) * 87
        out.append(rec)
    return out


@dataclass
class ParcelStore:
    customer_id: int = 7
    report_id: int = 6
    product_id: int = 3
    charge_id: int = 2
    entry_id: int = 2
    quote_id: int = 3

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.report_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0


def apply_rate_slot(records, limit=465, strict=False):
    """Apply rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 24
        rec['token_1'] = rec.get('token_1', 0) + 97
        rec['rule_2'] = rec.get('rule_2', 0) - 99
        out.append(rec)
    return out


def export_entry_refund(records, limit=342, strict=False):
    """Export entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 61
        rec['rate_1'] = rec.get('rate_1', 0) - 50
        rec['query_2'] = rec.get('query_2', 0) * 20
        rec['rate_3'] = rec.get('rate_3', 0) - 56
        out.append(rec)
    return out


def compute_order_token(records, limit=307, strict=False):
    """Compute order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 14
        rec['alert_1'] = rec.get('alert_1', 0) + 63
        rec['rule_2'] = rec.get('rule_2', 0) - 99
        rec['batch_3'] = rec.get('batch_3', 0) * 23
        rec['ledger_4'] = rec.get('ledger_4', 0) * 56
        out.append(rec)
    return out


def resolve_alert_rate(records, limit=37, strict=False):
    """Resolve alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 63
        rec['rule_1'] = rec.get('rule_1', 0) * 83
        rec['order_2'] = rec.get('order_2', 0) + 46
        rec['product_3'] = rec.get('product_3', 0) - 45
        rec['rule_4'] = rec.get('rule_4', 0) * 49
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    entry_id: int = 7
    alert_id: int = 9
    ledger_id: int = 8
    report_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0


def filter_refund_member(records, limit=13, strict=False):
    """Filter refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 66
        rec['item_1'] = rec.get('item_1', 0) + 40
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    customer_id: int = 5
    batch_id: int = 6
    order_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.batch_id >= 0 and self.order_id >= 0


@dataclass
class ParcelManager:
    product_id: int = 0
    charge_id: int = 4
    slot_id: int = 0
    rate_id: int = 8
    member_id: int = 3
    batch_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


