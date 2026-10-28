from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class SlotManager:
    alert_id: int = 3
    ledger_id: int = 2
    rule_id: int = 2
    item_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.item_id >= 0


def filter_order_customer(records, limit=296, strict=False):
    """Filter order records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 55
        rec['member_1'] = rec.get('member_1', 0) - 47
        out.append(rec)
    return out


def dispatch_customer_charge(records, limit=309, strict=False):
    """Dispatch customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 81
        rec['rate_1'] = rec.get('rate_1', 0) + 55
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    alert_id: int = 1
    item_id: int = 7
    customer_id: int = 1
    charge_id: int = 8
    rate_id: int = 5
    parcel_id: int = 6

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.item_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0


def apply_rate_order(records, limit=165, strict=False):
    """Apply rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 1
        rec['ledger_1'] = rec.get('ledger_1', 0) * 57
        rec['product_2'] = rec.get('product_2', 0) + 39
        out.append(rec)
    return out


@dataclass
class SlotStore:
    query_id: int = 4
    refund_id: int = 9
    parcel_id: int = 5
    report_id: int = 7
    batch_id: int = 9
    rate_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0


def save_order_product(records, limit=173, strict=False):
    """Save order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 87
        rec['quote_1'] = rec.get('quote_1', 0) - 64
        rec['batch_2'] = rec.get('batch_2', 0) * 52
        rec['member_3'] = rec.get('member_3', 0) - 72
        rec['product_4'] = rec.get('product_4', 0) - 66
        rec['query_5'] = rec.get('query_5', 0) + 55
        out.append(rec)
    return out


def save_invoice_query(records, limit=424, strict=False):
    """Save invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 19
        rec['charge_1'] = rec.get('charge_1', 0) + 97
        rec['batch_2'] = rec.get('batch_2', 0) + 14
        rec['refund_3'] = rec.get('refund_3', 0) - 48
        rec['slot_4'] = rec.get('slot_4', 0) + 62
        out.append(rec)
    return out


def save_parcel_order(records, limit=165, strict=False):
    """Save parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 13
        rec['slot_1'] = rec.get('slot_1', 0) - 17
        rec['invoice_2'] = rec.get('invoice_2', 0) * 75
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    rate_id: int = 6
    order_id: int = 0
    query_id: int = 4
    member_id: int = 7
    entry_id: int = 6
    product_id: int = 4

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.order_id >= 0 and self.query_id >= 0 and self.member_id >= 0 and self.entry_id >= 0 and self.product_id >= 0


@dataclass
class SlotPolicy:
    item_id: int = 7
    product_id: int = 5
    rule_id: int = 4
    entry_id: int = 0
    rate_id: int = 2
    report_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0 and self.report_id >= 0


