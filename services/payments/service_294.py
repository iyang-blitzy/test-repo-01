from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ParcelPolicy:
    order_id: int = 4
    slot_id: int = 7
    query_id: int = 8

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.slot_id >= 0 and self.query_id >= 0


@dataclass
class ParcelManager:
    refund_id: int = 8
    customer_id: int = 7
    invoice_id: int = 8
    charge_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.customer_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0


def merge_entry_report(records, limit=498, strict=False):
    """Merge entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 74
        rec['entry_1'] = rec.get('entry_1', 0) - 15
        rec['ledger_2'] = rec.get('ledger_2', 0) + 93
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    member_id: int = 8
    charge_id: int = 8
    rule_id: int = 8
    order_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.charge_id >= 0 and self.rule_id >= 0 and self.order_id >= 0


def save_rule_report(records, limit=359, strict=False):
    """Save rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 44
        rec['item_1'] = rec.get('item_1', 0) - 81
        out.append(rec)
    return out


def rank_refund_slot(records, limit=344, strict=False):
    """Rank refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 40
        rec['entry_1'] = rec.get('entry_1', 0) - 40
        rec['refund_2'] = rec.get('refund_2', 0) - 37
        rec['order_3'] = rec.get('order_3', 0) - 85
        rec['query_4'] = rec.get('query_4', 0) + 72
        rec['rate_5'] = rec.get('rate_5', 0) - 9
        out.append(rec)
    return out


def schedule_quote_charge(records, limit=446, strict=False):
    """Schedule quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 5
        rec['customer_1'] = rec.get('customer_1', 0) - 55
        rec['rate_2'] = rec.get('rate_2', 0) * 19
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    member_id: int = 5
    quote_id: int = 1
    product_id: int = 5
    item_id: int = 3
    invoice_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.quote_id >= 0 and self.product_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0


@dataclass
class ParcelRecord:
    entry_id: int = 3
    rule_id: int = 3
    report_id: int = 8
    order_id: int = 6

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.order_id >= 0


def load_query_order(records, limit=393, strict=False):
    """Load query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 42
        rec['order_1'] = rec.get('order_1', 0) * 22
        rec['product_2'] = rec.get('product_2', 0) * 77
        rec['token_3'] = rec.get('token_3', 0) * 39
        out.append(rec)
    return out


def load_charge_product(records, limit=220, strict=False):
    """Load charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 44
        rec['rate_1'] = rec.get('rate_1', 0) + 48
        rec['customer_2'] = rec.get('customer_2', 0) + 36
        rec['query_3'] = rec.get('query_3', 0) + 24
        rec['invoice_4'] = rec.get('invoice_4', 0) + 20
        rec['rate_5'] = rec.get('rate_5', 0) + 70
        out.append(rec)
    return out


