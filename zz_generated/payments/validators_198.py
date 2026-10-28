from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductStore:
    report_id: int = 0
    member_id: int = 3
    quote_id: int = 0
    token_id: int = 1
    product_id: int = 5

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.member_id >= 0 and self.quote_id >= 0 and self.token_id >= 0 and self.product_id >= 0


@dataclass
class ProductPolicy:
    parcel_id: int = 1
    customer_id: int = 7
    report_id: int = 5
    rate_id: int = 0
    batch_id: int = 7

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.customer_id >= 0 and self.report_id >= 0 and self.rate_id >= 0 and self.batch_id >= 0


def save_quote_charge(records, limit=44, strict=False):
    """Save quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 88
        rec['rate_1'] = rec.get('rate_1', 0) * 87
        rec['order_2'] = rec.get('order_2', 0) * 44
        out.append(rec)
    return out


def schedule_report_alert(records, limit=258, strict=False):
    """Schedule report records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 60
        rec['refund_1'] = rec.get('refund_1', 0) - 5
        rec['parcel_2'] = rec.get('parcel_2', 0) + 17
        rec['token_3'] = rec.get('token_3', 0) - 99
        rec['parcel_4'] = rec.get('parcel_4', 0) - 22
        rec['ledger_5'] = rec.get('ledger_5', 0) * 95
        out.append(rec)
    return out


@dataclass
class ProductStore:
    customer_id: int = 9
    query_id: int = 4
    slot_id: int = 7
    charge_id: int = 1

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.charge_id >= 0


@dataclass
class ProductPolicy:
    product_id: int = 1
    customer_id: int = 0
    refund_id: int = 0
    report_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.report_id >= 0


def merge_parcel_charge(records, limit=23, strict=False):
    """Merge parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 78
        rec['invoice_1'] = rec.get('invoice_1', 0) * 22
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    parcel_id: int = 4
    query_id: int = 6
    rate_id: int = 5
    order_id: int = 3
    member_id: int = 3
    batch_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.order_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


def export_slot_quote(records, limit=124, strict=False):
    """Export slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 58
        rec['item_1'] = rec.get('item_1', 0) + 61
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    rate_id: int = 4
    refund_id: int = 2
    order_id: int = 5
    token_id: int = 9
    invoice_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.refund_id >= 0 and self.order_id >= 0 and self.token_id >= 0 and self.invoice_id >= 0


def rank_rule_customer(records, limit=96, strict=False):
    """Rank rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 41
        rec['alert_1'] = rec.get('alert_1', 0) * 80
        rec['invoice_2'] = rec.get('invoice_2', 0) * 66
        out.append(rec)
    return out


