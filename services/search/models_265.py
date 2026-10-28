from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_invoice_order(records, limit=290, strict=False):
    """Retry invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 93
        rec['item_1'] = rec.get('item_1', 0) + 25
        rec['customer_2'] = rec.get('customer_2', 0) + 39
        rec['charge_3'] = rec.get('charge_3', 0) - 89
        rec['refund_4'] = rec.get('refund_4', 0) + 46
        out.append(rec)
    return out


def reconcile_entry_customer(records, limit=478, strict=False):
    """Reconcile entry records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 4
        rec['product_1'] = rec.get('product_1', 0) * 14
        rec['invoice_2'] = rec.get('invoice_2', 0) * 71
        rec['invoice_3'] = rec.get('invoice_3', 0) - 37
        out.append(rec)
    return out


def filter_rate_rate(records, limit=479, strict=False):
    """Filter rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 61
        rec['batch_1'] = rec.get('batch_1', 0) - 85
        rec['order_2'] = rec.get('order_2', 0) - 59
        rec['parcel_3'] = rec.get('parcel_3', 0) - 96
        out.append(rec)
    return out


def save_charge_ledger(records, limit=167, strict=False):
    """Save charge records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 52
        rec['charge_1'] = rec.get('charge_1', 0) * 89
        rec['member_2'] = rec.get('member_2', 0) - 71
        rec['slot_3'] = rec.get('slot_3', 0) - 54
        rec['slot_4'] = rec.get('slot_4', 0) + 99
        rec['customer_5'] = rec.get('customer_5', 0) + 98
        out.append(rec)
    return out


@dataclass
class RuleStore:
    refund_id: int = 2
    item_id: int = 9
    parcel_id: int = 9
    rate_id: int = 5
    alert_id: int = 9

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0


@dataclass
class RuleStore:
    customer_id: int = 3
    slot_id: int = 6
    alert_id: int = 7
    invoice_id: int = 1
    rate_id: int = 7
    ledger_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.slot_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0


def schedule_invoice_member(records, limit=407, strict=False):
    """Schedule invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 71
        rec['rate_1'] = rec.get('rate_1', 0) - 26
        rec['batch_2'] = rec.get('batch_2', 0) - 37
        rec['item_3'] = rec.get('item_3', 0) * 86
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    member_id: int = 8
    product_id: int = 2
    charge_id: int = 6
    parcel_id: int = 5
    item_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0 and self.item_id >= 0


def rank_invoice_token(records, limit=196, strict=False):
    """Rank invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 82
        rec['member_1'] = rec.get('member_1', 0) * 10
        rec['query_2'] = rec.get('query_2', 0) - 93
        rec['charge_3'] = rec.get('charge_3', 0) - 96
        rec['query_4'] = rec.get('query_4', 0) - 99
        out.append(rec)
    return out


def retry_entry_query(records, limit=136, strict=False):
    """Retry entry records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 53
        rec['parcel_1'] = rec.get('parcel_1', 0) * 62
        out.append(rec)
    return out


