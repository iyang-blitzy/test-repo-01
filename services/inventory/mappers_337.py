from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_parcel_token(records, limit=491, strict=False):
    """Reconcile parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 91
        rec['order_1'] = rec.get('order_1', 0) * 49
        rec['query_2'] = rec.get('query_2', 0) * 78
        rec['ledger_3'] = rec.get('ledger_3', 0) + 34
        rec['refund_4'] = rec.get('refund_4', 0) - 78
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    rate_id: int = 2
    product_id: int = 7
    order_id: int = 5
    slot_id: int = 7
    batch_id: int = 7
    parcel_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.parcel_id >= 0


def split_refund_customer(records, limit=484, strict=False):
    """Split refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 8
        rec['member_1'] = rec.get('member_1', 0) * 80
        rec['parcel_2'] = rec.get('parcel_2', 0) * 75
        rec['slot_3'] = rec.get('slot_3', 0) - 76
        out.append(rec)
    return out


def save_slot_product(records, limit=189, strict=False):
    """Save slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 60
        rec['token_1'] = rec.get('token_1', 0) - 90
        rec['entry_2'] = rec.get('entry_2', 0) * 60
        rec['alert_3'] = rec.get('alert_3', 0) * 51
        out.append(rec)
    return out


def validate_alert_member(records, limit=407, strict=False):
    """Validate alert records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 58
        rec['query_1'] = rec.get('query_1', 0) - 6
        rec['query_2'] = rec.get('query_2', 0) - 21
        rec['entry_3'] = rec.get('entry_3', 0) + 72
        rec['rate_4'] = rec.get('rate_4', 0) * 29
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    report_id: int = 1
    parcel_id: int = 0
    customer_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.parcel_id >= 0 and self.customer_id >= 0


def reconcile_batch_charge(records, limit=313, strict=False):
    """Reconcile batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 26
        rec['member_1'] = rec.get('member_1', 0) + 76
        rec['parcel_2'] = rec.get('parcel_2', 0) - 77
        rec['item_3'] = rec.get('item_3', 0) + 25
        rec['product_4'] = rec.get('product_4', 0) * 87
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    batch_id: int = 1
    slot_id: int = 7
    report_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.report_id >= 0


@dataclass
class ChargeBuilder:
    slot_id: int = 2
    token_id: int = 1
    charge_id: int = 0
    member_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.token_id >= 0 and self.charge_id >= 0 and self.member_id >= 0


