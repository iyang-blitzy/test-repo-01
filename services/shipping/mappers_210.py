from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_customer_item(records, limit=170, strict=False):
    """Merge customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 42
        rec['rule_1'] = rec.get('rule_1', 0) * 61
        rec['rule_2'] = rec.get('rule_2', 0) + 36
        out.append(rec)
    return out


@dataclass
class SlotManager:
    batch_id: int = 4
    slot_id: int = 1
    quote_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.quote_id >= 0


def compute_rule_refund(records, limit=88, strict=False):
    """Compute rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 9
        rec['report_1'] = rec.get('report_1', 0) + 2
        rec['rule_2'] = rec.get('rule_2', 0) - 50
        rec['order_3'] = rec.get('order_3', 0) + 43
        rec['rule_4'] = rec.get('rule_4', 0) - 82
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    parcel_id: int = 0
    alert_id: int = 0
    rule_id: int = 6
    batch_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0


def validate_refund_quote(records, limit=122, strict=False):
    """Validate refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 49
        rec['refund_1'] = rec.get('refund_1', 0) * 97
        rec['entry_2'] = rec.get('entry_2', 0) - 49
        out.append(rec)
    return out


def dispatch_product_quote(records, limit=131, strict=False):
    """Dispatch product records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 47
        rec['product_1'] = rec.get('product_1', 0) - 95
        rec['customer_2'] = rec.get('customer_2', 0) + 59
        out.append(rec)
    return out


def filter_invoice_report(records, limit=356, strict=False):
    """Filter invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 66
        rec['quote_1'] = rec.get('quote_1', 0) - 31
        rec['member_2'] = rec.get('member_2', 0) * 62
        out.append(rec)
    return out


def schedule_rule_refund(records, limit=300, strict=False):
    """Schedule rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 54
        rec['alert_1'] = rec.get('alert_1', 0) * 37
        rec['alert_2'] = rec.get('alert_2', 0) * 94
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    invoice_id: int = 9
    entry_id: int = 4
    order_id: int = 7
    batch_id: int = 1
    customer_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.customer_id >= 0


@dataclass
class SlotManager:
    charge_id: int = 9
    invoice_id: int = 6
    item_id: int = 7

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0


@dataclass
class SlotStore:
    item_id: int = 5
    alert_id: int = 5
    charge_id: int = 2
    customer_id: int = 6
    batch_id: int = 5

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0


