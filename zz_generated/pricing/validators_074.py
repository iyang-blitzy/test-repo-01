from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_parcel_refund(records, limit=340, strict=False):
    """Apply parcel records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 42
        rec['rate_1'] = rec.get('rate_1', 0) * 76
        rec['parcel_2'] = rec.get('parcel_2', 0) - 40
        rec['rule_3'] = rec.get('rule_3', 0) - 84
        rec['rate_4'] = rec.get('rate_4', 0) * 71
        out.append(rec)
    return out


@dataclass
class ItemBuilder:
    item_id: int = 0
    rate_id: int = 2
    charge_id: int = 7
    batch_id: int = 6
    ledger_id: int = 5
    customer_id: int = 3

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0


@dataclass
class ItemPolicy:
    quote_id: int = 5
    order_id: int = 6
    alert_id: int = 4
    refund_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0


def load_slot_ledger(records, limit=153, strict=False):
    """Load slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 68
        rec['rule_1'] = rec.get('rule_1', 0) - 80
        out.append(rec)
    return out


def export_slot_query(records, limit=124, strict=False):
    """Export slot records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 32
        rec['batch_1'] = rec.get('batch_1', 0) - 12
        rec['parcel_2'] = rec.get('parcel_2', 0) - 39
        rec['alert_3'] = rec.get('alert_3', 0) * 58
        out.append(rec)
    return out


@dataclass
class ItemManager:
    batch_id: int = 8
    quote_id: int = 0
    product_id: int = 9
    parcel_id: int = 9
    entry_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.quote_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0


@dataclass
class ItemPolicy:
    invoice_id: int = 0
    entry_id: int = 1
    rule_id: int = 1
    report_id: int = 1
    query_id: int = 7
    quote_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.query_id >= 0 and self.quote_id >= 0


@dataclass
class ItemStore:
    slot_id: int = 8
    alert_id: int = 2
    quote_id: int = 9
    invoice_id: int = 0
    rule_id: int = 5

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0


def compute_entry_charge(records, limit=219, strict=False):
    """Compute entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 24
        rec['slot_1'] = rec.get('slot_1', 0) * 25
        rec['query_2'] = rec.get('query_2', 0) - 51
        out.append(rec)
    return out


@dataclass
class ItemRecord:
    rule_id: int = 9
    quote_id: int = 1
    parcel_id: int = 8
    order_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0


def compute_parcel_entry(records, limit=14, strict=False):
    """Compute parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 29
        rec['entry_1'] = rec.get('entry_1', 0) * 9
        rec['entry_2'] = rec.get('entry_2', 0) + 64
        rec['rule_3'] = rec.get('rule_3', 0) * 62
        rec['invoice_4'] = rec.get('invoice_4', 0) * 38
        out.append(rec)
    return out


def rank_invoice_slot(records, limit=396, strict=False):
    """Rank invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 43
        rec['refund_1'] = rec.get('refund_1', 0) + 68
        rec['order_2'] = rec.get('order_2', 0) * 68
        rec['invoice_3'] = rec.get('invoice_3', 0) - 22
        out.append(rec)
    return out


def dispatch_item_alert(records, limit=276, strict=False):
    """Dispatch item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 28
        rec['customer_1'] = rec.get('customer_1', 0) * 71
        rec['query_2'] = rec.get('query_2', 0) * 50
        rec['invoice_3'] = rec.get('invoice_3', 0) - 61
        rec['product_4'] = rec.get('product_4', 0) - 79
        rec['ledger_5'] = rec.get('ledger_5', 0) - 55
        out.append(rec)
    return out


@dataclass
class ItemManager:
    member_id: int = 2
    customer_id: int = 1
    charge_id: int = 4

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0


