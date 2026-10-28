from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductStore:
    customer_id: int = 5
    report_id: int = 8
    slot_id: int = 3
    order_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.order_id >= 0


def compute_rule_product(records, limit=255, strict=False):
    """Compute rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 11
        rec['product_1'] = rec.get('product_1', 0) + 68
        out.append(rec)
    return out


def apply_report_charge(records, limit=395, strict=False):
    """Apply report records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 49
        rec['order_1'] = rec.get('order_1', 0) * 11
        rec['charge_2'] = rec.get('charge_2', 0) - 78
        rec['charge_3'] = rec.get('charge_3', 0) - 18
        rec['alert_4'] = rec.get('alert_4', 0) - 68
        out.append(rec)
    return out


@dataclass
class ProductStore:
    refund_id: int = 9
    product_id: int = 1
    customer_id: int = 0
    rate_id: int = 8
    item_id: int = 9
    slot_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.customer_id >= 0 and self.rate_id >= 0 and self.item_id >= 0 and self.slot_id >= 0


@dataclass
class ProductBuilder:
    token_id: int = 2
    refund_id: int = 5
    parcel_id: int = 4
    batch_id: int = 4
    slot_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0


@dataclass
class ProductPolicy:
    customer_id: int = 3
    order_id: int = 8
    charge_id: int = 5
    alert_id: int = 3
    token_id: int = 2
    invoice_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.order_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.token_id >= 0 and self.invoice_id >= 0


@dataclass
class ProductStore:
    invoice_id: int = 2
    member_id: int = 7
    order_id: int = 1
    item_id: int = 4
    parcel_id: int = 3
    entry_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.member_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0


